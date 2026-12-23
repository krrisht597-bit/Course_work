# Step 2 — Test & Debug Notes (found and fixed without AI)

**Bug found:** In the AI's original code (`2_ai_original.py`), the line
`quantity = int(quantity)` has no `try/except`. Sending a non-numeric value
(e.g. `quantity=two`) or omitting the field crashes the request with an
**unhandled `ValueError`**, which Django turns into an **HTTP 500 Internal
Server Error** — not the clean HTTP 400 the spec asked for.

**What I changed:** wrapped the `int()` conversion in a `try/except
(TypeError, ValueError)` that returns a proper `400` JSON error, and added an
upfront check that `customer_name`, `item`, and `quantity` are all present
before doing anything else (also returns `400`, not a crash).

**Why it needed it:** an API should never return a raw 500 stack trace for
bad *client* input — invalid input is an expected case (400), while 500 is
reserved for genuine server-side failures. The AI's version conflated the
two, which is exactly the "improvement/bug" this step asked to find.

---

## Live proof (evidence in place of Postman screenshots)

### AI's original code — valid request works, invalid input crashes
```
POST /test/place-order/   customer_name=Neha&item=Pasta&quantity=2
-> 201 {"id":1,"customer_name":"Neha","item":"Pasta","quantity":2}

POST /test/place-order/   customer_name=Neha&item=Pasta&quantity=two
-> 500 Internal Server Error
   Exception Type: ValueError  (Django debug page, "int() invalid literal")
```

### My corrected code — same valid request works, bad input now returns clean 400
```
POST /test/place-order/   customer_name=Neha&item=Pasta&quantity=2
-> 201 {"id":2,"customer_name":"Neha","item":"Pasta","quantity":2}

POST /test/place-order/   customer_name=Neha&item=Pasta&quantity=two
-> 400 {"error":"Quantity must be a valid integer."}

POST /test/place-order/   customer_name=Neha&item=Pasta&quantity=-3
-> 400 {"error":"Quantity must be a positive integer."}

POST /test/place-order/   customer_name=Neha&item=Pasta
-> 400 {"error":"customer_name, item, and quantity are all required."}
```

(This was run against a local Django dev server with `curl`, which serves the
same purpose as a Postman screenshot — request, response body, and HTTP
status code are all shown above.)
