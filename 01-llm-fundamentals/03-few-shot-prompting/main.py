import json
import urllib.request
import urllib.error

from examples import FEW_SHOT_EXAMPLES

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen3.5:4b"

SYSTEM_PROMPT = """
You are a sentiment classification assistant.

Classify customer feedback into exactly one of these categories:
Positive
Negative
Neutral
Mixed

Return only the category name.
Do not provide explanations.
"""

def build_messages(mode, user_input):

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

    if mode == "one-shot":
        examples = FEW_SHOT_EXAMPLES[:1]

    elif mode == "few-shot":
        examples = FEW_SHOT_EXAMPLES

    else:
        examples = []

    for example in examples:
        messages.append({
            "role": "user",
            "content": f"Feedback: {example['input']}"
        })

        messages.append({
            "role": "assistant",
            "content": example["output"]
        })

    messages.append({
        "role": "user",
        "content": f"Feedback: {user_input}"
    })

    return messages

def send_request(messages):

    data = json.dumps({
        "model": MODEL,
        "messages": messages,
        "stream": False
    }).encode("utf-8")

    request = urllib.request.Request(
        OLLAMA_URL,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            result = json.loads(response.read().decode("utf-8"))

        return result["message"]["content"]

    except urllib.error.HTTPError as e:
        print(f"HTTP Error: {e.code} - {e.reason}")

    except urllib.error.URLError:
        print("Unable to connect to Ollama. Check whether it is running.")

    except Exception as e:
        print(f"Unexpected error: {e}")

    return None

def main():

    print("Few-shot Prompting Experiment")
    print("1. Zero-shot")
    print("2. One-shot")
    print("3. Few-shot")

    choices = {
        "1": "zero-shot",
        "2": "one-shot",
        "3": "few-shot"
    }

    choice = input("Select prompting technique: ").strip()

    if choice not in choices:
        print("Invalid selection.")
        return

    mode = choices[choice]

    user_input = input("Enter customer feedback: ").strip()

    if not user_input:
        print("Feedback cannot be empty.")
        return

    messages = build_messages(mode, user_input)

    response = send_request(messages)

    if response is not None:
        print(f"\nTechnique: {mode}")
        print(f"Classification: {response}")


if __name__ == "__main__":
    main()