
/* =========================================================
   Harbor Lights - Cart + Checkout Logic
   Requires: js/api.js

   Features:
   - Cart display and quantity controls
   - Fetch customer details using Room Number
   - Auto-fill guest name and email
   - Dummy payment and order creation
   ========================================================= */


/* =========================
   CART HELPERS
========================= */

function getCart() {
    try {
        var saved = JSON.parse(localStorage.getItem("cart"));

        if (!Array.isArray(saved)) return [];

        return saved
            .filter(function (item) {
                return item && item.id !== undefined && item.id !== null;
            })
            .map(function (item) {
                return {
                    id: String(item.id),
                    name: item.name || "Food item",
                    price: Number(item.price) || 0,
                    image: item.image || "",
                    quantity: Math.max(1, parseInt(item.quantity, 10) || 1)
                };
            });
    } catch (error) {
        return [];
    }
}


function saveCart(cart) {
    localStorage.setItem("cart", JSON.stringify(cart));
}


function cartTotal(cart) {
    return cart.reduce(function (sum, item) {
        return sum + Number(item.price) * item.quantity;
    }, 0);
}


function changeQuantity(foodId, change) {
    var cart = getCart();

    var item = cart.find(function (entry) {
        return entry.id === String(foodId);
    });

    if (!item) return;

    item.quantity += change;

    if (item.quantity < 1) {
        cart = cart.filter(function (entry) {
            return entry.id !== String(foodId);
        });
    }

    if (item.quantity > 50) {
        item.quantity = 50;
    }

    saveCart(cart);
}


function removeFromCart(foodId) {
    saveCart(
        getCart().filter(function (item) {
            return item.id !== String(foodId);
        })
    );
}


/* =========================
   CHECKOUT
========================= */

function initCheckout(ids) {
    var itemsBox = document.getElementById(ids.items);
    var totalBox = document.getElementById(ids.total);
    var payButton = document.getElementById(ids.button);
    var messageBox = document.getElementById(ids.message);
    var form = document.getElementById(ids.form);

    var detailsBox = document.getElementById("booking-details");
    var nameInput = document.getElementById("customer_name");
    var emailInput = document.getElementById("customer_email");
    var phoneInput = document.getElementById("customer_phone");
    var roomInput = document.getElementById("room_number");

    if (
        !itemsBox || !totalBox || !payButton ||
        !messageBox || !form || !detailsBox ||
        !nameInput || !emailInput || !phoneInput || !roomInput
    ) {
        console.error("Checkout error: One or more required HTML elements are missing.");
        return;
    }

    var lookupSequence = 0;


    /* ---------- MESSAGES ---------- */

    function showMessage(type, html) {
        messageBox.innerHTML =
            '<div class="alert alert-' + type + '">' + html + '</div>';
    }


    function resetPayButton() {
        payButton.textContent = "Pay Now";
        payButton.disabled = getCart().length === 0;
    }


    /* ---------- CART DISPLAY ---------- */

    function renderCart() {
        var cart = getCart();

        if (cart.length === 0) {
            itemsBox.innerHTML =
                '<div class="text-center">' +
                    '<p>Your cart is empty.</p>' +
                    '<a href="restaurant.html" class="btn btn-primary">' +
                        'Go to Restaurant' +
                    '</a>' +
                '</div>';

            totalBox.textContent = "0.00";
            resetPayButton();
            return;
        }

        itemsBox.innerHTML = cart.map(function (item) {
            var lineTotal =
                (Number(item.price) * item.quantity).toFixed(2);

            var imageName = String(item.image || "").replace(/^\/+/, "");

            return (
                '<div class="d-flex align-items-center mb-3">' +

                    '<img src="images/' + escapeHtml(imageName) + '"' +
                    ' alt="' + escapeHtml(item.name) + '"' +
                    ' style="width:60px;height:60px;object-fit:cover;margin-right:12px;">' +

                    '<div class="flex-grow-1">' +

                        '<strong>' + escapeHtml(item.name) + '</strong><br>' +

                        '<small>$' + Number(item.price).toFixed(2) +
                        ' each</small><br>' +

                        '<span class="cart-controls">' +

                            '<button type="button"' +
                            ' class="btn btn-sm btn-outline-secondary"' +
                            ' data-act="dec"' +
                            ' data-id="' + escapeHtml(item.id) + '">' +
                                '&minus;' +
                            '</button> ' +

                            '<strong class="mx-2">' +
                                item.quantity +
                            '</strong> ' +

                            '<button type="button"' +
                            ' class="btn btn-sm btn-outline-secondary"' +
                            ' data-act="inc"' +
                            ' data-id="' + escapeHtml(item.id) + '">' +
                                '+' +
                            '</button> ' +

                            '<button type="button"' +
                            ' class="btn btn-sm btn-link text-danger"' +
                            ' data-act="remove"' +
                            ' data-id="' + escapeHtml(item.id) + '">' +
                                'Remove' +
                            '</button>' +

                        '</span>' +

                    '</div>' +

                    '<div><strong>$' + lineTotal + '</strong></div>' +

                '</div>'
            );
        }).join("");

        totalBox.textContent = cartTotal(cart).toFixed(2);

        resetPayButton();
    }


    itemsBox.addEventListener("click", function (event) {
        var button = event.target.closest("button[data-act]");

        if (!button) return;

        var id = button.getAttribute("data-id");
        var action = button.getAttribute("data-act");

        if (action === "inc") changeQuantity(id, 1);
        if (action === "dec") changeQuantity(id, -1);
        if (action === "remove") removeFromCart(id);

        renderCart();
    });


    /* ---------- BOOKING DETAILS ---------- */

    function clearGuestFields() {
        nameInput.value = "";
        emailInput.value = "";
    }


    function showBookingDetails(booking) {
        nameInput.value = booking.guest_name || "";
        emailInput.value = booking.guest_email || "";

        if (booking.room && booking.room.room_number) {
            roomInput.value = booking.room.room_number;
        }

        detailsBox.innerHTML =
            '<div class="border rounded p-3 mb-3">' +

                '<div><strong>Guest:</strong> ' +
                    escapeHtml(booking.guest_name || "") +
                '</div>' +

                '<div><strong>Email:</strong> ' +
                    escapeHtml(booking.guest_email || "") +
                '</div>' +

                '<div><strong>Room:</strong> ' +
                    escapeHtml(booking.room.room_number || "") +
                    ' (' + escapeHtml(booking.room.room_type || "") + ')' +
                '</div>' +

                '<div><strong>Guests:</strong> ' +
                    escapeHtml(String(booking.guests || 1)) +
                '</div>' +

                '<div><strong>Check-in:</strong> ' +
                    escapeHtml(booking.check_in || "") +
                '</div>' +

                '<div><strong>Check-out:</strong> ' +
                    escapeHtml(booking.check_out || "") +
                '</div>' +

            '</div>';
    }


    /*
       Fetch booking details from the Django endpoint:
       /api/room-customer-info/?room_id=...

       The backend must verify that the booking belongs
       to the authenticated customer.
    */

    async function findBooking(roomNumber) {
        if (!isLoggedIn()) {
            return {
                error:
                    'Please <a href="' + loginUrl() + '">' +
                    'login</a> first.'
            };
        }

        try {
            var result = await apiFetch(
                "/room-customer-info/?room_id=" +
                encodeURIComponent(roomNumber.trim())
            );

            if (!result.ok) {
                var serverMessage =
                    result.data && result.data.message
                        ? result.data.message
                        : errorMessage(result.status, result.data);

                return {
                    error: escapeHtml(serverMessage)
                };
            }

            var data = result.data;

            if (
                !data ||
                data.found !== true ||
                !data.customer ||
                !data.room
            ) {
                return {
                    error: "The server did not return valid booking details."
                };
            }

            /*
              Convert RoomCustomerInfoAPI response to the
              format used by the rest of this checkout code.
            */

            return {
                booking: {
                    id: data.customer.booking_id,

                    guest_name: data.customer.full_name,
                    guest_email: data.customer.email,

                    room: {
                        id: data.room.id,
                        room_number: data.room.room_number,
                        room_type: data.room.room_type,
                        price: data.room.price
                    },

                    guests: data.customer.guests,
                    check_in: data.customer.check_in,
                    check_out: data.customer.check_out,
                    status: data.customer.status
                }
            };

        } catch (error) {
            return {
                error: escapeHtml(
                    error.message || "Unable to contact the booking server."
                )
            };
        }
    }


    /* ---------- AUTO-FILL WHEN ROOM NUMBER CHANGES ---------- */

    async function previewBooking() {
        var currentLookup = ++lookupSequence;
        var roomNumber = roomInput.value.trim();

        clearGuestFields();

        if (!roomNumber) {
            detailsBox.innerHTML = "";
            return;
        }

        detailsBox.innerHTML =
            '<div class="alert alert-info">' +
                'Searching your booking...' +
            '</div>';

        var found = await findBooking(roomNumber);

        // Ignore an old response if the user has typed another room.
        if (currentLookup !== lookupSequence) {
            return;
        }

        if (found.error) {
            clearGuestFields();

            detailsBox.innerHTML =
                '<div class="alert alert-danger">' +
                    found.error +
                '</div>';

            return;
        }

        showBookingDetails(found.booking);
    }


    // Search when the user finishes entering the room number.
    roomInput.addEventListener("change", previewBooking);

    roomInput.addEventListener("keydown", function (event) {
        if (event.key === "Enter") {
            event.preventDefault();
            previewBooking();
        }
    });


    /* ---------- PAY / CREATE ORDER ---------- */

    form.addEventListener("submit", async function (event) {
        event.preventDefault();

        var cart = getCart();

        if (cart.length === 0) {
            showMessage("danger", "Your cart is empty.");
            return;
        }

        var roomNumber = roomInput.value.trim();

        if (!roomNumber) {
            showMessage("danger", "Please enter your Room Number.");
            return;
        }

        payButton.disabled = true;
        payButton.textContent = "Checking booking...";
        messageBox.innerHTML = "";

        // Always validate the booking again before creating an order.
        var found = await findBooking(roomNumber);

        if (found.error) {
            clearGuestFields();

            detailsBox.innerHTML =
                '<div class="alert alert-danger">' +
                    found.error +
                '</div>';

            showMessage("danger", found.error);
            resetPayButton();
            return;
        }

        var booking = found.booking;

        showBookingDetails(booking);

        payButton.textContent = "Processing Payment...";

        try {
            // Dummy/test payment simulation only.
            await new Promise(function (resolve) {
                setTimeout(resolve, 1500);
            });

            var result = await apiFetch("/orders/", {
                method: "POST",

                body: {
                    booking_id: booking.id,

                    customer_name: booking.guest_name,
                    customer_email: booking.guest_email,
                    customer_phone: phoneInput.value.trim(),

                    room_number: booking.room.room_number,

                    // The backend should calculate actual prices.
                    items: cart.map(function (item) {
                        return {
                            id: item.id,
                            quantity: item.quantity
                        };
                    }),

                    payment_method: "Dummy Payment",
                    payment_status: "Paid",
                    order_status: "Confirmed"
                }
            });

            if (!result.ok) {
                throw new Error(
                    errorMessage(result.status, result.data)
                );
            }

            localStorage.removeItem("cart");

            showMessage(
                "success",
                "<strong>Test payment successful!</strong><br>" +
                "Your order has been confirmed.<br>" +
                "Order ID: " + escapeHtml(String(result.data.id || ""))
            );

            payButton.textContent = "Payment Successful";

            setTimeout(function () {
                window.location.href =
                    "order-confirmation.html?id=" +
                    encodeURIComponent(result.data.id);
            }, 1200);

        } catch (error) {
            showMessage(
                "danger",
                escapeHtml(error.message || "Unable to create the order.")
            );

            resetPayButton();
        }
    });


    /* ---------- INITIALIZE ---------- */

    try {
        renderCart();
    } catch (error) {
        console.error("Cart error:", error);

        itemsBox.innerHTML =
            '<p class="text-danger">' +
                'Unable to show your cart. ' +
                '<a href="restaurant.html">Go to Restaurant</a>' +
            '</p>';
    }
}
