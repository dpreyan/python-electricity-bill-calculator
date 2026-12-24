# Python Electricity Bill Calculator
# Author: Dhanush Preyan L

print("=" * 50)
print("          ELECTRICITY BILL CALCULATOR")
print("          Billing Cycle: Nov-Dec 2026")
print("=" * 50)

# Customer information
customer_name = input("Enter your name: ").strip()

# Electricity consumption validation
try:
    units_consumed = int(input("Enter units consumed: "))

except ValueError:
    print("Invalid input. Please enter a whole number.")

else:
    if not customer_name:
        print("Invalid input. Customer name cannot be empty.")

    elif units_consumed < 0:
        print("Invalid reading. Units cannot be negative.")
        print("Please contact your electricity provider.")

    else:
        # Determine electricity charges
        if units_consumed > 500:
            bill_amount = 3000

        elif units_consumed > 200:
            bill_amount = 1500

        elif units_consumed > 100:
            bill_amount = 900

        else:
            bill_amount = 0

        # Display bill summary
        print()
        print("=" * 50)
        print("                BILL SUMMARY")
        print("=" * 50)

        print(f"Customer Name    : {customer_name}")
        print(f"Units Consumed   : {units_consumed}")
        print(f"Total Amount     : ₹{bill_amount:,.2f}")

        print("-" * 50)

        # Display payment status
        if bill_amount == 0:
            print("Payment Status   : NIL PAYMENT")
            print("Eligible for the free electricity tier.")

        else:
            print("Payment Status   : PAYMENT REQUIRED")
            print("Please pay your bill before the due date.")

        print("=" * 50)

print("\nThank you for using the Electricity Bill Calculator!")
