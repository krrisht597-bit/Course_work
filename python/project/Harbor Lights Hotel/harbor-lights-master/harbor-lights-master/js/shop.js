/* =========================================================
   Harbor Lights - cart + checkout logic (needs js/api.js)
   Used by cart.html and checkout.html.
   The cart lives in localStorage under the key "cart":
       [{ id, name, price, image, quantity }]
   The price here is ONLY for display. The server ignores it
   and uses the real price from the database.
   ========================================================= */

function getCart() {
    try { return JSON.parse(localStorage.getItem("cart")) || []; }
    catch (e) { return []; }
}

function saveCart(cart) { localStorage.setItem("cart", JSON.stringify(cart)); }

function cartTotal(cart) {
    return cart.reduce(function (sum, item) {
        return sum + Number(item.price) * item.quantity;
    }, 0);
}

function changeQuantity(foodId, change) {
    var cart = getCart();
    var item = cart.find(function (i) { return i.id === foodId; });
    if (!item) return;
    item.quantity += change;
    if (item.quantity < 1) cart = cart.filter(function (i) { return i.id !== foodId; });
    if (item.quantity > 50) item.quantity = 50;
    saveCart(cart);
}

function removeFromCart(foodId) {
    saveCart(getCart().filter(function (i) { return i.id !== foodId; }));
}

function initCheckout(ids) {
    var itemsBox = document.getElementById(ids.items);
    var totalBox = document.getElementById(ids.total);
    var payButton = document.getElementById(ids.button);
    var messageBox = document.getElementById(ids.message);
    var form = document.getElementById(ids.form);
    var bookingSelect = document.getElementById("booking_id");
    var detailsBox = document.getElementById("booking-details");

    var bookings = [];
    var bookingsReady = false;

    function showMessage(type, html) {
        messageBox.innerHTML = '<div class="alert alert-' + type + '">' + html + "</div>";
    }

    /* ---------- cart ---------- */
    function renderCart() {
        var cart = getCart();

        if (cart.length === 0) {
            itemsBox.innerHTML =
                '<div class="text-center"><p>Your cart is empty.</p>' +
                '<a href="restaurant.html" class="btn btn-primary">Go to Restaurant</a></div>';
            totalBox.textContent = "0.00";
            updatePayButton();
            return;
        }

        itemsBox.innerHTML = cart.map(function (item) {
            var line = (Number(item.price) * item.quantity).toFixed(2);
            return (
                '<div class="d-flex align-items-center mb-3">' +
                  '<img src="images/' + escapeHtml(item.image) + '" alt="' + escapeHtml(item.name) + '" ' +
                       'style="width:60px;height:60px;object-fit:cover;margin-right:12px;">' +
                  '<div class="flex-grow-1">' +
                    "<strong>" + escapeHtml(item.name) + "</strong><br>" +
                    "<small>$" + Number(item.price).toFixed(2) + " each</small><br>" +
                    '<span class="cart-controls">' +
                      '<button type="button" class="btn btn-sm btn-outline-secondary" data-act="dec" data-id="' + escapeHtml(item.id) + '">&minus;</button> ' +
                      '<strong class="mx-2">' + item.quantity + "</strong> " +
                      '<button type="button" class="btn btn-sm btn-outline-secondary" data-act="inc" data-id="' + escapeHtml(item.id) + '">+</button> ' +
                      '<button type="button" class="btn btn-sm btn-link text-danger" data-act="remove" data-id="' + escapeHtml(item.id) + '">Remove</button>' +
                    "</span>" +
                  "</div>" +
                  "<div><strong>$" + line + "</strong></div>" +
                "</div>"
            );
        }).join("");

        totalBox.textContent = cartTotal(cart).toFixed(2);
        updatePayButton();
    }

    itemsBox.addEventListener("click", function (event) {
        var button = event.target.closest("button[data-act]");
        if (!button) return;
        var id = button.getAttribute("data-id");
        var act = button.getAttribute("data-act");
        if (act === "inc") changeQuantity(id, 1);
        if (act === "dec") changeQuantity(id, -1);
        if (act === "remove") removeFromCart(id);
        renderCart();
    });

    function updatePayButton() {
        payButton.disabled = !(getCart().length > 0 && bookingsReady && bookingSelect.value);
    }

    /* ---------- bookings ---------- */
    function isActive(booking) {
        var today = new Date().toISOString().slice(0, 10);
        return booking.status !== "Cancelled" && booking.check_out >= today;
    }

    function bookingLabel(b) {
        return "Room " + b.room.room_number + " (" + b.room.room_type + ") - " +
               b.check_in + " to " + b.check_out;
    }

    function selectedBooking() {
        return bookings.find(function (b) { return b.id === bookingSelect.value; });
    }

    function showBookingDetails() {
        var b = selectedBooking();
        if (!b) {
            detailsBox.innerHTML = "";
            document.getElementById("room_number").value = "";
            updatePayButton();
            return;
        }

        document.getElementById("room_number").value = b.room.room_number;
        // every time another booking is selected, use that booking's guest name + email
        document.getElementById("customer_name").value = b.guest_name;
        document.getElementById("customer_email").value = b.guest_email;

        detailsBox.innerHTML =
            '<div class="border rounded p-3 mb-3">' +
              "<div><strong>Guest:</strong> " + escapeHtml(b.guest_name) + "</div>" +
              "<div><strong>Email:</strong> " + escapeHtml(b.guest_email) + "</div>" +
              "<div><strong>Room:</strong> " + escapeHtml(b.room.room_number) + " (" + escapeHtml(b.room.room_type) + ")</div>" +
              "<div><strong>Guests:</strong> " + b.guests + "</div>" +
              "<div><strong>Check-in:</strong> " + escapeHtml(b.check_in) + "</div>" +
              "<div><strong>Check-out:</strong> " + escapeHtml(b.check_out) + "</div>" +
            "</div>";
        updatePayButton();
    }

    bookingSelect.addEventListener("change", showBookingDetails);

    async function loadBookings() {
        if (!isLoggedIn()) {
            bookingSelect.innerHTML = '<option value="">Please login first</option>';
            detailsBox.innerHTML =
                '<div class="alert alert-warning">Please login to place a food order. ' +
                '<a href="' + loginUrl() + '">Login here</a></div>';
            return;
        }

        bookingSelect.innerHTML = '<option value="">Loading your bookings...</option>';

        try {
            var result = await apiFetch("/bookings/");
            if (!result.ok) throw new Error(errorMessage(result.status, result.data));

            bookings = result.data.filter(isActive);
            bookingsReady = true;

            if (bookings.length === 0) {
                bookingSelect.innerHTML = '<option value="">No booking found</option>';
                detailsBox.innerHTML =
                    '<div class="alert alert-info">You don\'t have any booking yet.<br>' +
                    '<a href="index.html#booking-form" class="btn btn-primary btn-sm mt-2">Book a Room</a></div>';
                updatePayButton();
                return;
            }

            if (bookings.length === 1) {
                bookingSelect.innerHTML = '<option value="' + escapeHtml(bookings[0].id) + '">' +
                    escapeHtml(bookingLabel(bookings[0])) + "</option>";
                bookingSelect.value = bookings[0].id;
            } else {
                bookingSelect.innerHTML = '<option value="">Select your booking</option>' +
                    bookings.map(function (b) {
                        return '<option value="' + escapeHtml(b.id) + '">' + escapeHtml(bookingLabel(b)) + "</option>";
                    }).join("");
            }
            showBookingDetails();
        } catch (error) {
            bookingSelect.innerHTML = '<option value="">Unable to load bookings</option>';
            detailsBox.innerHTML = '<div class="alert alert-danger">' + escapeHtml(error.message) + "</div>";
        }
    }

    /* ---------- pay (dummy payment) ---------- */
    form.addEventListener("submit", async function (event) {
        event.preventDefault();

        var cart = getCart();
        if (cart.length === 0) { showMessage("danger", "Your cart is empty."); return; }
        if (!isLoggedIn()) { showMessage("danger", "Please login first."); return; }
        if (!bookingSelect.value) { showMessage("danger", "Please select your booking."); return; }

        payButton.disabled = true;
        payButton.textContent = "Processing Payment...";
        messageBox.innerHTML = "";

        // Pretend to talk to a payment gateway (dummy / test payment)
        await new Promise(function (resolve) { setTimeout(resolve, 1500); });

        try {
            var result = await apiFetch("/orders/", {
                method: "POST",
                body: {
                    booking_id: bookingSelect.value,
                    customer_name: document.getElementById("customer_name").value.trim(),
                    customer_email: document.getElementById("customer_email").value.trim(),
                    customer_phone: document.getElementById("customer_phone").value.trim(),
                    // only id + quantity: the server looks up the real price
                    items: cart.map(function (i) { return { id: i.id, quantity: i.quantity }; })
                }
            });

            if (!result.ok) throw new Error(errorMessage(result.status, result.data));

            localStorage.removeItem("cart");
            showMessage("success",
                "<strong>Payment Successful!</strong><br>Your order has been confirmed.<br>Order ID: " +
                escapeHtml(result.data.id));
            payButton.textContent = "Payment Successful";

            setTimeout(function () {
                window.location.href = "order-confirmation.html?id=" + encodeURIComponent(result.data.id);
            }, 1200);
        } catch (error) {
            showMessage("danger", escapeHtml(error.message));
            payButton.textContent = "Pay Now";
            updatePayButton();
        }
    });

    renderCart();
    loadBookings();
}
