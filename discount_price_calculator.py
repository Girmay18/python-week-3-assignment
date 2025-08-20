# Week 3 Assignment - Discount Calculator

def calculate_discount(price, discount_percent):
    """
    Calculates the final price after applying a discount.
    If discount is 20% or higher, apply it.
    Otherwise, return the original price.
    """
    if discount_percent >= 20:
        discount_amount = (discount_percent / 100) * price
        return price - discount_amount
    else:
        return price


# ---- Main program ----
if __name__ == "__main__":
    try:
        original_price = float(input("Enter the original price of the item: "))
        discount = float(input("Enter the discount percentage: "))

        final_price = calculate_discount(original_price, discount)

        print(f"The final price is: {final_price:.2f}")

    except ValueError:
        print("Invalid input. Please enter numeric values.")
