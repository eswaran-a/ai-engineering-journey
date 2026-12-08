from openai import OpenAI
from prompts import (
    DIRECT_PROMPT,
    UNCERTAINTY_PROMPT,
    FALSE_ASSUMPTION_PROMPT,
    FALSE_ASSUMPTION_GUARD_PROMPT,
    UNGROUNDED_QUESTION,
    GROUNDED_PROMPT
)

MODEL = "gpt-6-luna"

client = OpenAI()


def ask_model(prompt, experiment_name):
    print(f"\n{'=' * 50}")
    print(experiment_name)
    print("=" * 50)

    response = client.responses.create(
        model=MODEL,
        input=prompt,
        max_output_tokens=300
    )

    print("\nResponse:")
    print(response.output_text)

    print("\nToken Usage:")
    print("Input:", response.usage.input_tokens)
    print("Output:", response.usage.output_tokens)
    print("Total:", response.usage.total_tokens)


def main():
    ask_model(DIRECT_PROMPT, "EXPERIMENT A: DIRECT PROMPT")

    ask_model(
        UNCERTAINTY_PROMPT,
        "EXPERIMENT B: UNCERTAINTY PROMPT"
    )

    ask_model(
        FALSE_ASSUMPTION_PROMPT,
        "EXPERIMENT C: FALSE ASSUMPTION"
    )

    ask_model(
        FALSE_ASSUMPTION_GUARD_PROMPT,
        "EXPERIMENT D: FALSE ASSUMPTION WITH VERIFICATION"
    )

    ask_model(
    UNGROUNDED_QUESTION,
    "EXPERIMENT E: UNGROUNDED ANSWER"
    )

    ask_model(
        GROUNDED_PROMPT,
        "EXPERIMENT F: GROUNDED ANSWER"
    )


if __name__ == "__main__":
    main()