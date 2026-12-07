from openai import OpenAI
from pricing import calculate_request_cost, calculate_monthly_cost, calculate_cost_per_1000_requests

INPUT_PRICE = 0.10
OUTPUT_PRICE = 0.50
MODEL = "gpt-6-luna"

def run_openai_experiment():

    client = OpenAI()

    response = client.responses.create(
        model=MODEL,
        input="Explain tokenization in AI in exactly three sentences.",
        max_output_tokens=200
    )

    usage = response.usage

    print(usage)

    input_tokens = usage.input_tokens
    output_tokens = usage.output_tokens

    cost = calculate_request_cost(
        input_tokens=input_tokens,
        output_tokens=output_tokens,
        input_price=INPUT_PRICE,
        output_price=OUTPUT_PRICE
    )

    print("\nOPENAI API EXPERIMENT")
    print("---------------------")

    print("Model:", MODEL)
    print("\nResponse:")
    print(response.output_text)

    print("\nToken Usage:")
    print("Input tokens:", input_tokens)
    print("Output tokens:", output_tokens)
    print("Total tokens:", usage.total_tokens)

    print("\nESTIMATED COST USING CONFIGURED RATES:")
    print(f"Input cost: ${cost['input_cost']:.8f}")
    print(f"Output cost: ${cost['output_cost']:.8f}")
    print(f"Total cost: ${cost['total_cost']:.8f}")

    print("\nTOKEN DETAILS:")

    print(
        "Cached input tokens:",
        usage.input_tokens_details.cached_tokens
    )

    print(
        "Reasoning tokens:",
        usage.output_tokens_details.reasoning_tokens
    )

    request_cost = cost["total_cost"]

    usage_report = calculate_monthly_cost(
        request_cost=request_cost,
        requests_per_day=10000
    )

    cost_per_1000 = calculate_cost_per_1000_requests(
        request_cost
    )

    print("\nPRODUCTION COST ESTIMATE")
    print("------------------------")
    print(f"Cost per request: ${request_cost:.8f}")
    print(f"Cost per 1,000 requests: ${cost_per_1000:.4f}")
    print(f"Daily cost: ${usage_report['daily_cost']:.4f}")
    print(f"Monthly cost: ${usage_report['monthly_cost']:.4f}")


if __name__ == "__main__":
    run_openai_experiment()