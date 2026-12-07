# Day 10 – Token Pricing

## Objective
Understand how LLM API pricing works and calculate the cost of individual requests and production workloads.

## Concepts Covered
- Input and output token pricing
- Cost per million tokens
- Cached input token pricing
- Reasoning token usage
- API usage metadata
- Daily and monthly cost estimation

## Implementation

Implemented Python functions to calculate:

- Input token cost
- Output token cost
- Total request cost
- Cached input cost
- Daily and monthly usage estimates

Integrated the OpenAI API to retrieve actual token usage from API responses.

## Example

Configured example rates:
- Input: $0.10 per million tokens
- Output: $0.50 per million tokens

For a request using 16 input tokens and 80 output tokens:

- Input cost: $0.00000160
- Output cost: $0.00004000
- Total cost: $0.00004160

These are example calculations using configured rates, not verified live billing rates.

### Experiment Results

![Token Cost](assets/screenshots/token-cost-calucation.png)

## Key Learnings

1. Input and output tokens can have different pricing.
2. Cached input tokens may have a reduced pricing rate.
3. Reasoning tokens are included in output token usage.
4. API responses provide token usage metadata.
5. Production cost estimates depend on request volume and token consumption.

## Technologies
- Python
- OpenAI Python SDK
- Ollama
- REST API
- JSON