def calculate_total(price, quantity):
    total = price * quantity
    return total

def main():
    item = str(input("Item: "))
    price = float(input("Price: "))
    quantity = int(input("Quantity: "))
    total = calculate_total(price, quantity)
    print(f"{quantity} {item} cost ${total:.2f}")

if __name__ == "__main__":
    main()