import csv

# Calculate shipped revenue, pending orders, and cancelled orders
def analyze_orders(filename):
    # Create dictionaries to store warehouse results
    shipped_revenue = {}
    pending_orders = {}
    cancelled_orders = 0

    # Read the orders from the CSV file
    with open(filename, "r", newline="") as file:
        reader = csv.DictReader(file)

        # Process each order in the file
        for row in reader:
            warehouse = row["warehouse"]
            status = row["status"].strip().lower()

            # Add the warehouse to the dictionaries if it is new
            if warehouse not in shipped_revenue:
                shipped_revenue[warehouse] = 0
                pending_orders[warehouse] = 0

            # Calculate revenue only for shipped orders
            if status == "shipped":
                quantity = int(row["quantity"])
                unit_price = float(row["unit_price"])
                shipped_revenue[warehouse] += quantity * unit_price

            # Count pending orders for each warehouse
            elif status == "pending":
                pending_orders[warehouse] += 1

            # Count cancelled orders
            elif status == "cancelled":
                cancelled_orders += 1

    return shipped_revenue, pending_orders, cancelled_orders


# Create the summary report
def create_summary(shipped_revenue, pending_orders, cancelled_orders):
    # Calculate total shipped revenue
    total_revenue = sum(shipped_revenue.values())

    # Find the warehouse with the most pending orders
    most_pending_warehouse = max(
        pending_orders,
        key=pending_orders.get
    )

    # Create an empty list to store summary lines
    summary = []

    # Add the shipped revenue heading
    summary.append("Shipped revenue by warehouse:")

    # Add warehouse revenue in alphabetical order
    for warehouse in sorted(shipped_revenue):
        revenue = shipped_revenue[warehouse]
        summary.append(f"{warehouse}: Rs {revenue:g}")

    # Add the cancelled order count
    summary.append(f"Orders cancelled: {cancelled_orders}")

    # Add the warehouse with the most pending orders
    summary.append(
        f"Warehouse with most pending orders: "
        f"{most_pending_warehouse} ({pending_orders[most_pending_warehouse]})"
    )

    # Add the total shipped revenue
    summary.append(f"Total shipped revenue: Rs {total_revenue:g}")

    return summary


# Save the summary lines to a text file
def save_summary(summary, filename):
    with open(filename, "w") as file:
        for line in summary:
            file.write(line + "\n")


# Run the program
def main():
    # Read and analyze the orders CSV file
    shipped_revenue, pending_orders, cancelled_orders = analyze_orders("orders.csv")

    # Generate the summary report
    summary = create_summary(
        shipped_revenue,
        pending_orders,
        cancelled_orders
    )

    # Print the summary report
    for line in summary:
        print(line)

    # Save the same summary report to summary.txt
    save_summary(summary, "summary.txt")


# Start the program
if __name__ == "__main__":
    main()
