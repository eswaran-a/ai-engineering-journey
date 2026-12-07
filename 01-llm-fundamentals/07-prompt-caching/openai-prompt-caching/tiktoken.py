import tiktoken
from prompts import SYSTEM_PROMPT, QUESTIONS

MODEL = "gpt-6-luna"


def count_tokens(text):
    encoding = tiktoken.get_encoding("o200k_base")
    return len(encoding.encode(text))


def main():
    system_tokens = count_tokens(SYSTEM_PROMPT)

    print("PROMPT TOKEN ANALYSIS")
    print("---------------------")
    print("Model:", MODEL)
    print("System prompt tokens:", system_tokens)

    for index, question in enumerate(QUESTIONS, start=1):
        question_tokens = count_tokens(question)

        print(f"\nQuestion {index}:")
        print("Question tokens:", question_tokens)
        print("Combined estimate:", system_tokens + question_tokens)


if __name__ == "__main__":
    main()