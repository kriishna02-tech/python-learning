product_price = float(input("Enter the product price: "))
quantity = float(input("Enter the quantity: "))
discount_percentage = float(input("Enter the discount percentage: "))
gst_percentage = float(input("Enter the GST percentage: "))

print("\n========== BILL ==========")
original_amount = product_price * quantity
print(f"Original amount:   {original_amount:.2f}")

discount_amount = original_amount * (discount_percentage / 100)
print(f"Discount amount:   {discount_amount:.2f}")

discounted_amount = original_amount - discount_amount
print(f"Discounted amount: {discounted_amount:.2f}")

gst_amount = discounted_amount * (gst_percentage / 100)
print(f"GST amount:        {gst_amount:.2f}")

final_bill = discounted_amount + gst_amount
print(f"Final bill:        {final_bill:.2f}")
print("==============================")