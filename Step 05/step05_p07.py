def calc_tip(bill, percent):
    tip = bill * percent
    print(f"Tip:   ${tip:.2f}")
    print(f"Total: ${(tip + bill):.2f}" )

bill = float(input("Bill amount: "))
percent = float(input("Tip percentage (as a decimal): "))
calc_tip(bill, percent)