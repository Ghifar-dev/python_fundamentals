print("===DISCOUNTMACHINEPY===")

while True:
    try:
        initial_price = int(input("What is the item's price? Rp"))
        if initial_price > 0:
            break
        print("A number less than or equal to 0 is not valid!")
    except ValueError:
        print("Must be a number!")

while True:
    try:
        discount_block1 = int(input("What is the discount percentage (0-100)? "))
        if 0 <= discount_block1 <= 100:
            break
        print("Enter a number between 0 and 100.")
    except ValueError:
        print("Enter a valid integer!")

discount_amount_1 = discount_block1 / 100 * initial_price
final_price_1 = initial_price - discount_amount_1

output_1 = input(
    "Is there an additional discount? (yes/no): "
).strip().lower()

additional_discount = 0

while True:
    if output_1 == "yes":
        try:
            additional_discount = int(
                input("What is the additional discount? (0 - 100): ")
            )
            if 0 <= additional_discount <= 100:
                break
            print("Enter a number between 0 and 100.")
        except ValueError:
            print("Enter a valid integer!")
    elif output_1 == "no":
        break
    else:
        output_1 = (
            input("Answer 'yes' or 'no' only: ").strip().lower()
        )

if output_1 == "no":
    print(f"Okay, so the discount you get is Rp {discount_amount_1} and what you have to pay is {final_price_1}")
elif output_1 == "yes":
    discount_amount_2 = final_price_1 * additional_discount / 100
    final_price_2 = final_price_1 - discount_amount_2
    print(
        f"You get a discount of Rp{discount_amount_2} and the price to pay is Rp {final_price_2}"
    )
