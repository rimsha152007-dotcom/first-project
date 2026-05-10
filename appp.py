import json

# ---------------- WELCOME MESSAGE ----------------
def welcome_brand():
    bold_green = "\033[1;32m"  # Bold green
    reset = "\033[0m"

    print(f"\nWelcome to {bold_green}Trend Tree{reset}! Enjoy shopping with us.\n")

# ---------------- DATA HANDLING ----------------
def load_data():
    try:
        with open("dataa.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {"sections": {}, "orders": [], "wishlist": []}

def save_data(data):
    with open("dataa.json", "w") as f:
        json.dump(data, f, indent=5)                 # jason.dump convert the python data & file into jason format 

# ---------------- SECTION / PRODUCT FLOW ----------------
def view_sections_products(data):
    while True:
        print("\nAvailable Sections:")
        for section in data["sections"]:
            print(f"- {section}")
        print("- back")

        section_input = input("Select section: ").strip()
        if section_input.lower() == "back":
            break

        section = next((s for s in data["sections"] if s.lower() == section_input.lower()), None)
        if not section:
            print("Invalid section.")
            continue

        products = data["sections"][section]
        print(f"\nProducts in {section}:")
        for p in products:
            print(f"- {p['name']} | Price: {p['price']}")

        print("\nOptions:")
        print("1. Add to Order")
        print("2. Add to Wishlist")
        print("3. Back")

        opt = input("Choose option: ").strip()
        if opt == "3":
            continue

        product_name_input = input("Enter product name: ").strip()           # .strip remove the extra spaces 
        product = next((p for p in products if p["name"].lower() == product_name_input.lower()), None)
        if not product:
            print("Product not found.")
            continue

        if opt == "1":
            try:
                qty = int(input("Enter quantity: "))
                if qty <= 0:
                    print("Quantity must be positive.")
                    continue
            except ValueError:
                print("Invalid quantity.")
                continue

            total = qty * product["price"]
            data["orders"].append({
                "section": section,
                "product": product["name"],
                "quantity": qty,
                "total": total
            })
            save_data(data)
            print(f"Order added: {product['name']} x{qty} | Total: {total}")

        elif opt == "2":
            data["wishlist"].append({
                "section": section,
                "product": product["name"],
                "price": product["price"]
            })
            save_data(data)
            print(f"Added to wishlist: {product['name']}")

        else:
            print("Invalid option.")

# ---------------- VIEW ORDERS ----------------
def view_orders(data):
    if not data["orders"]:
        print("No orders found.")
        return

    print("\nYour Orders:")
    for i, o in enumerate(data["orders"], 1):                    # enumerate func iretive while keeping track of the index 
        print(f"{i}. {o['product']} | Qty: {o['quantity']} | Total: {o['total']}")

# ---------------- VIEW WISHLIST ----------------
def view_wishlist(data):
    if not data["wishlist"]:
        print("Wishlist is empty.")
        return

    print("\nYour Wishlist:")
    for i, w in enumerate(data["wishlist"], 1):
        print(f"{i}. {w['product']} | Price: {w['price']}")

# ---------------- MAIN MENU ----------------
def main():
    welcome_brand()
    data = load_data()

    while True:
        print("\n--- Menu ---")
        print("1. View Sections")
        print("2. View Orders")
        print("3. View Wishlist")
        print("4. Exit")

        choice = input("Enter choice: ").strip()
        if choice == "1":
            view_sections_products(data)
        elif choice == "2":
            view_orders(data)
        elif choice == "3":
            view_wishlist(data)
        elif choice == "4":
            print("Thank you for visiting Trend Tree!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()