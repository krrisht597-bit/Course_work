/* =========================================================
   Harbor Lights - shared API helper (loaded on every page
   that talks to the Django backend).

   Change the backend address in ONE place only:
   either edit the line below, or set window.API_BASE before
   this file is loaded.
   ========================================================= */
var API_BASE = window.API_BASE || "http://127.0.0.1:8000/api";

/* ---------- token helpers ---------- */
function getToken() { return localStorage.getItem("access_token"); }
function isLoggedIn() { return !!getToken(); }

function saveTokens(data) {
    localStorage.setItem("access_token", data.access);
    localStorage.setItem("refresh_token", data.refresh);
    if (data.username) localStorage.setItem("username", data.username);
    localStorage.setItem("is_staff", data.is_staff ? "1" : "0");
}

function clearTokens() {
    ["access_token", "refresh_token", "username", "is_staff"].forEach(function (k) {
        localStorage.removeItem(k);
    });
}

function loginUrl() {
    var page = location.pathname.split("/").pop() || "index.html";
    return "login.html?next=" + encodeURIComponent(page + location.search);
}

function redirectToLogin() { window.location.href = loginUrl(); }

function logout() {
    clearTokens();
    window.location.href = "login.html";
}

function escapeHtml(value) {
    return String(value === undefined || value === null ? "" : value)
        .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
        .replace(/"/g, "&quot;").replace(/'/g, "&#39;");
}

/* ---------- friendly error messages ---------- */
function errorMessage(status, data) {
    if (status === 401) return "Please login first.";
    if (status === 403) return "You don't have permission to do this.";
    if (status >= 500) return "Something went wrong on the server. Please try again.";
    if (data && typeof data === "object") {
        if (typeof data.message === "string") return data.message;
        if (typeof data.detail === "string") return data.detail;
    }
    if (status === 404) return "Not found.";
    return "Request failed. Please check your details and try again.";
}

/* ---------- fetch wrapper: automatic token refresh ----------
   Every page already calls fetch(`${API_BASE}/...`). This wrapper
   sits on top of fetch and, ONLY when the request carried a
   Bearer token and the server answers 401:
     1. tries to get a new access token with the refresh token
     2. repeats the request once with the new token
     3. if refresh fails -> clears tokens and goes to login.html
   Network failures become a readable message.
   ------------------------------------------------------------ */
(function () {
    var nativeFetch = window.fetch.bind(window);
    var refreshing = null;

    function isApiUrl(url) {
        return typeof url === "string" && url.indexOf(API_BASE) === 0;
    }

    function refreshAccessToken() {
        var refresh = localStorage.getItem("refresh_token");
        if (!refresh) return Promise.resolve(null);

        if (!refreshing) {
            refreshing = nativeFetch(API_BASE + "/token/refresh/", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ refresh: refresh })
            }).then(function (res) {
                if (!res.ok) return null;
                return res.json().then(function (data) {
                    localStorage.setItem("access_token", data.access);
                    if (data.refresh) localStorage.setItem("refresh_token", data.refresh);
                    return data.access;
                });
            }).catch(function () {
                return null;
            }).then(function (token) {
                refreshing = null;
                return token;
            });
        }
        return refreshing;
    }

    window.fetch = async function (url, options) {
        options = options || {};
        var response;

        try {
            response = await nativeFetch(url, options);
        } catch (error) {
            if (isApiUrl(url)) {
                throw new Error("Unable to connect to server. Please check that the backend is running.");
            }
            throw error;
        }

        if (!isApiUrl(url) || response.status !== 401) return response;
        if (/\/(login|register|token\/refresh)\/?$/.test(url)) return response;

        var headers = options.headers || {};
        var hadToken = headers.Authorization || headers.authorization;
        if (!hadToken) return response;   // not logged in -> caller shows "Please login first."

        var newToken = await refreshAccessToken();
        if (!newToken) {
            clearTokens();
            redirectToLogin();
            return response;
        }

        var retryHeaders = Object.assign({}, headers);
        delete retryHeaders.authorization;
        retryHeaders.Authorization = "Bearer " + newToken;
        return nativeFetch(url, Object.assign({}, options, { headers: retryHeaders }));
    };
})();

/* ---------- apiFetch: JSON in, {ok, status, data} out ----------
   path example: "/bookings/"      options: {method, body}
   The token is added automatically when the user is logged in.   */
async function apiFetch(path, options) {
    options = options || {};
    var headers = { "Content-Type": "application/json" };
    var token = getToken();
    if (token && options.auth !== false) headers.Authorization = "Bearer " + token;

    var response = await fetch(API_BASE + path, {
        method: options.method || "GET",
        headers: headers,
        body: options.body ? JSON.stringify(options.body) : undefined
    });

    var data = null;
    try { data = await response.json(); } catch (e) { data = null; }

    return { ok: response.ok, status: response.status, data: data };
}
