# Security review of the bicycle shop

**Who:** the example solution · **When:** December 2026 · **What:** `shop.py`, a practice app of MiloCyberCourse, on my own computer

## Summary for the owner

Anybody could see all your customers, with their addresses and orders, without an account. Customers could decide for themselves what they pay. And anybody could read files of your office through the page with the manuals. All of this is repaired in the new version. The first thing to put online is the repair of the staff page and of the prices, because those two cost you customers and money today.

## Findings

### 1. Everybody can open the page of the staff

- **Severity:** critical
- **Where:** `/staff`, function `staff()`
- **What can happen:** a stranger sees the name, the address and the order of every customer.
- **Proof:** with the cookie `role=staff`, which I made up myself, the page shows all orders.
- **Repair:** the role now comes from `USERS`, by the name in the session. A visitor can change a cookie, but not the server's own list.

### 2. The search gives data that isn't public

- **Severity:** high
- **Where:** `/search`, function `search()`
- **What can happen:** the visitor's text becomes a part of the SQL command. That shows hidden products, and with more effort other tables.
- **Proof:** a search for `' OR 1=1 --` also shows the electric bike that comes in March.
- **Repair:** the command has a `?`, and the text travels separately. So it's always a text, and never a command.

### 3. Customers choose their own price

- **Severity:** high
- **Where:** `/buy`, function `buy()`
- **What can happen:** the shop sells everything for 1 euro.
- **Proof:** I sent the form with `price=1`, and got a lock of 25 euros for 1 euro.
- **Repair:** the price comes from the database. The form doesn't have a price any more.

### 4. The manuals page reads other files

- **Severity:** high
- **Where:** `/manual`, function `manual()`
- **What can happen:** every file that the app can read is public, such as the purchase prices.
- **Proof:** `/manual?file=../office/suppliers.txt` shows the list of suppliers.
- **Repair:** the app first finds out where the path really leads, and only gives files inside `manuals`.

### 5. Customers can read each other's orders

- **Severity:** high
- **Where:** `/order`, function `order()`
- **What can happen:** by counting the number up, a customer collects all addresses.
- **Proof:** logged in as kim, `/order?id=501` shows ada's order and address.
- **Repair:** the function asks whose order it is. Only the customer and the staff get to see it.

### 6. A review can have a script in it

- **Severity:** medium
- **Where:** `/product`, function `product()`
- **What can happen:** the script runs for everybody who opens the page, and can do what that person can do.
- **Proof:** the review `<script>alert(1)</script>` opened a window.
- **Repair:** `html.escape()` where the review goes into the page, and the header Content-Security-Policy as a second layer.

### 7. A link cancels an order

- **Severity:** medium
- **Where:** `/cancel`, function `cancel()`
- **What can happen:** a customer clicks on a link in a mail, and loses the order.
- **Proof:** a page of my own with a link to `http://localhost:8080/cancel?id=502` cancelled kim's order.
- **Repair:** cancelling needs a form of our own page, with a token that only our page knows.
