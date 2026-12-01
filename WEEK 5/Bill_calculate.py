
total_revenue = 0
customer_count = 0

while True:
    units = int(input("\nEnter units consumed (-1 to stop): "))

    # Stop the program
    if units == -1:
        break

    # Reject negative values
    if units < 0:
        print("Invalid units! Please enter a positive number.")
        continue

    # Calculate bill using progressive rates
    if units <= 100:
        bill = units * 10

    elif units <= 200:
        bill = (100 * 10) + ((units - 100) * 15)

    elif units <= 300:
        bill = (100 * 10) + (100 * 15) + ((units - 200) * 20)

    else:
        bill = (100 * 10) + (100 * 15) + (100 * 20) + ((units - 300) * 25)

    customer_count += 1
    total_revenue += bill

    print("Customer Bill: Rs.", bill)

# Display total revenue
print("\n++++++++++++++++++++++++++++")
print("Total Customers:", customer_count)
print("Total Revenue: Rs.", total_revenue)
print("Billing process ended.")
