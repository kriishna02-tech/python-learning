INPUT_COST_PER_MILLION = 2.50
OUTPUT_COST_PER_MILLION = 10.00
TOKENS_PER_MILLION = 1_000_000

# Initialize variables
curr_total_cost = 0.0
successful_requests = 0
rejected_requests = 0
total_input_tokens = 0
total_output_tokens = 0

# Accept budget
total_budget = float(input("Enter the budget (USD): "))

# Process API requests
while True:
    input_token = int(input("\nEnter input tokens: "))
    output_token = int(input("Enter output tokens: "))

    # Exit condition
    if input_token == 0 and output_token == 0:
        break

    # Validate tokens
    if input_token < 0 or output_token < 0:
        print("Request rejected: Invalid token count")
        rejected_requests += 1
        continue

    # Calculate request cost
    input_token_cost = (
        input_token * INPUT_COST_PER_MILLION
    ) / TOKENS_PER_MILLION

    output_token_cost = (
        output_token * OUTPUT_COST_PER_MILLION
    ) / TOKENS_PER_MILLION

    request_cost = input_token_cost + output_token_cost

    # Check budget with rounding
    if round(curr_total_cost + request_cost, 10) > round(total_budget, 10):
        print("Request rejected: Insufficient budget")
        rejected_requests += 1
        continue

    # Update accepted request statistics
    curr_total_cost += request_cost
    total_input_tokens += input_token
    total_output_tokens += output_token
    successful_requests += 1

    print("Request accepted")

# Calculate average safely
if successful_requests > 0:
    average_cost = curr_total_cost / successful_requests
else:
    average_cost = 0.0

remaining_budget = max(0.0, total_budget - curr_total_cost)

# Generate final report
print("\n========== API USAGE REPORT ==========")
print(f"Successful requests: {successful_requests}")
print(f"Rejected requests: {rejected_requests}")
print(f"Total input tokens: {total_input_tokens}")
print(f"Total output tokens: {total_output_tokens}")
print(f"Total cost: ${curr_total_cost:.4f}")
print(f"Remaining budget: ${remaining_budget:.4f}")
print(f"Average request cost: ${average_cost:.4f}")
print("======================================")