# Pricing per 1,000,000 tokens (USD)
INPUT_COST_PER_MILLION = 2.50
OUTPUT_COST_PER_MILLION = 10.00
TOKENS_PER_MILLION = 1_000_000

DAYS_PER_MONTH = 30
DAYS_PER_YEAR = 365

# Sample usage inputs
input_tokens_per_request = int(input("Enter input tokens per request: "))
output_tokens_per_request = int(input("Enter output tokens per request: "))
requests_per_day = int(input("Enter requests per day: "))
usd_to_inr_rate = float(input("Enter USD to INR rate: "))

# Per-request cost calculations
input_cost_per_request = (input_tokens_per_request / TOKENS_PER_MILLION) * INPUT_COST_PER_MILLION
output_cost_per_request = (output_tokens_per_request / TOKENS_PER_MILLION) * OUTPUT_COST_PER_MILLION
total_cost_per_request = input_cost_per_request + output_cost_per_request

# Time-period cost projections
daily_cost_usd = total_cost_per_request * requests_per_day
monthly_cost_usd = daily_cost_usd * DAYS_PER_MONTH
yearly_cost_usd = daily_cost_usd * DAYS_PER_YEAR

# Currency conversion
monthly_cost_inr = monthly_cost_usd * usd_to_inr_rate

print()
print("========== AI COST REPORT ==========")
print()
print(f"Input cost per request: ${input_cost_per_request:.3f}")
print(f"Output cost per request: ${output_cost_per_request:.3f}")
print(f"Total cost per request: ${total_cost_per_request:.3f}")
print()
print(f"Daily cost: ${daily_cost_usd:.2f}")
print(f"Monthly cost: ${monthly_cost_usd:.2f}")
print(f"Yearly cost: ${yearly_cost_usd:.2f}")
print()
print(f"Monthly cost in INR: Rs. {monthly_cost_inr:.2f}")
print()
print("====================================")