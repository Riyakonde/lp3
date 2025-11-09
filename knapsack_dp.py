def knapsack_dp(weight, value, capacity):
    n = len(weight)
    # Create DP table with (n+1) rows and (capacity+1) columns, all zeros
    dp = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]

    # Step 1: Fill the DP table
    for i in range(1, n + 1):
        for w in range(1, capacity + 1):
            if weight[i - 1] <= w:
                # Option 1: Include this item
                # Option 2: Exclude this item
                dp[i][w] = max(
                    value[i - 1] + dp[i - 1][w - weight[i - 1]],
                    dp[i - 1][w]
                )
            else:
                # Item can't fit → copy value from previous row
                dp[i][w] = dp[i - 1][w]

    # Step 2: Backtrack to find selected items
    max_value = dp[n][capacity]
    selected_items = []
    w = capacity
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:  # item i was used
            selected_items.append(i - 1)
            w -= weight[i - 1]
    selected_items.reverse()

    # Step 3: Return result
    return max_value, selected_items


if __name__ == "__main__":
    # Take user input
    n = int(input("Enter the number of items: "))
    values = []
    weights = []

    for i in range(n):
        val = int(input(f"Enter value of item {i + 1}: "))
        wei = int(input(f"Enter weight of item {i + 1}: "))
        values.append(val)
        weights.append(wei)

    capacity = int(input("Enter maximum capacity: "))

    # Run knapsack function
    max_value, selected_items = knapsack_dp(weights, values, capacity)

    # Display results
    print("\nItems | Value | Weight | Selected")
    print("-" * 35)
    for i in range(n):
        selected = "Yes" if i in selected_items else "No"
        print(f"{i + 1:5d} | {values[i]:5d} | {weights[i]:6d} | {selected:8s}")

    print("-" * 35)
    print(f"The maximum value is: {max_value}")
