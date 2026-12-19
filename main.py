from fastapi import FastAPI
app = FastAPI(title="PyKart API")
products = {
    "P101": {"name": "Smartphone X1", "category": "Mobiles", "price": 14999, "stock": 10},
    "P102": {"name": "Wireless Earbuds", "category": "Mobiles", "price": 1999, "stock": 4},
    "P103": {"name": "Cotton T-Shirt", "category": "Fashion", "price": 499, "stock": 40},
    "P104": {"name": "Running Shoes", "category": "Fashion", "price": 2499, "stock": 0},
    "P105": {"name": "Python Basics Book", "category": "Books", "price": 399, "stock": 15},
}
cart = {"P101": 1, "P103": 3, "P105": 2}
recent_orders = ["P103", "P101", "P103", "P105", "P101", "P103"]
@app.get("/")
def home():
    return {"message": "Welcome to PyKart! Open /docs to see every page of the API."}

# Ticket 1  //done  took out names outside the loop
@app.get("/products")
def all_products():
    names = []
    for product in products.values():
        names.append(product["name"])
    return {"count": len(names), "products": names}


# Ticket 2  //done  added += instead of = in the for loop to add to items
@app.get("/cart-total")
def cart_total():
    total = 0
    items = 0
    for product_id, quantity in cart.items():
        price = products[product_id]["price"]
        total += price * quantity
        items = items + quantity
    return {"items": items, "total": total}


# Ticket 3
@app.get("/price-table/{product_id}")
def price_table(product_id: str, max_qty: int = 5):
    product_id = product_id.strip().upper()
    if product_id not in products:
        return {"error": "Product not found"}

    price = products[product_id]["price"]
    prices = {}
    for qty in range(1, max_qty+1):
        prices[qty] = price * qty
    return {"product": products[product_id]["name"], "prices": prices}


# Ticket 4 //done    added -1 in step
@app.get("/sale-countdown")
def sale_countdown(start: int = 5):
    numbers = []
    for second in range(start, 0, -1):
        numbers.append(second)
    return {"countdown": numbers, "message": "Flash sale is live!"}


# Ticket 5      //done   changed len(phone) to len(phone)-4 in the for loop to hide all digits except last 4
@app.get("/mask-phone")
def mask_phone(phone: str):
    phone = phone.replace(" ", "")
    masked = ""
    # Hide every digit except the last 4
    for i in range(len(phone)):
        if i < len(phone) - 4:
            masked = masked + "*"
        else:
            masked = masked + phone[i]
    return {"masked": masked}


# Ticket 6  //done    changed spent to spent + price in while loop condition
@app.get("/budget-buy")
def budget_buy(product_id: str, budget: int):
    product_id = product_id.strip().upper()
    if product_id not in products:
        return {"error": "Product not found"}

    price = products[product_id]["price"]
    count = 0
    spent = 0
    # Keep buying one more while the next one still fits in the budget
    while spent + price <= budget:
        spent = spent + price
        count = count + 1
    return {"product": products[product_id]["name"], "count": count,
            "spent": spent, "left": budget - spent}


# Ticket 7  //done  used continue to skip out of stock products
@app.get("/in-stock")
def in_stock():
    available = []
    for product in products.values():
        if product["stock"] == 0:
            continue
        available.append(product["name"])
    return {"in_stock": available}


# Ticket 8  //done   break indentation corrected
@app.get("/search")
def search(q: str):
    q = q.strip().lower()
    result = "No product found"
    checked = 0
    for product_id, product in products.items():
        checked = checked + 1
        if q in product["name"].lower():
            result = product_id + " - " + product["name"]
            break
    return {"result": result, "products_checked": checked}


# Ticket 9
@app.get("/recently-bought")
def recently_bought():
    unique = set()
    for product_id in recent_orders:
        unique.add(products[product_id]["name"])
    return {"recently_bought": sorted(unique)}


# Ticket 10 // logical error , swapped counts[category] = 1 & counts[category] = counts[category] + 1
@app.get("/category-count")
def category_count():
    counts = {}
    for product in products.values():
        category = product["category"]
        if category not in counts:
            counts[category] = 1
        else:
            counts[category] = counts[category] + 1
    return {"counts": counts}
