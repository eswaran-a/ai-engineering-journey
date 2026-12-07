from openai import OpenAI
from prompts import SYSTEM_PROMPT, QUESTIONS

MODEL = "gpt-6-luna"

client = OpenAI()


def send_request(question):
    response = client.responses.create(
        model=MODEL,
        input=[
            {
                "role": "developer",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": question
            }
        ],
        max_output_tokens=150
    )

    usage = response.usage

    print("\nMODEL:", MODEL)
    print("QUESTION:", question)
    print("\nRESPONSE:")
    print(response.output_text)

    print("\nTOKEN USAGE")
    print("Input tokens:", usage.input_tokens)
    print("Output tokens:", usage.output_tokens)
    print("Total tokens:", usage.total_tokens)

    print(
        "Cached input tokens:",
        usage.input_tokens_details.cached_tokens
    )

    print(
        "Cache write tokens:",
        usage.input_tokens_details.cache_write_tokens
    )

    print(
        "30-minute cache writes:",
        usage.input_tokens_details.cache_write_tokens_details.ttl_30m_tokens
    )

    print(
        "12-hour cache writes:",
        usage.input_tokens_details.cache_write_tokens_details.ttl_12h_tokens
    )


if __name__ == "__main__":
    send_request(QUESTIONS[2])