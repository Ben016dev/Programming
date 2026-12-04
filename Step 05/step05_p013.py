PIZZA_PRICE = 11.99
TAX_RATE = 0.0675

def get_pizza_count():
    pizza_count = 0
    while pizza_count > 10 or pizza_count < 1:
        pizza_count = int(input("How many whole pizzas (1-10): "))
        if pizza_count > 10 or pizza_count < 1:
            print("Please enter 1 to 10.")
    return pizza_count

def calculate_subtotal(pizza_count):
	subtotal = pizza_count * PIZZA_PRICE
	return subtotal


def calculate_tax(subtotal):
	tax = subtotal * TAX_RATE
	return tax


def print_receipt(name, pizza_count, subtotal, tax):
    print("--- Order for {name} ---")
    print(f"Pizzas:    {pizza_count}")
    print(f"Subtotal:  ${subtotal:.2f}")
    print(f"Tax:       ${tax:.2f}")
    print(f"Total:     ${subtotal + tax:.2f}")

def main():
    name = input("Name for the order: ")
    pizza_count = get_pizza_count()
    subtotal = calculate_subtotal(pizza_count)
    tax = calculate_tax(subtotal)
    print_receipt(name, pizza_count, subtotal, tax)

if __name__ == "__main__":
    main()