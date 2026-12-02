import json
import urllib.request
import urllib.error

from prompts import DIRECT_PROMPT, COT_PROMPT

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen3.5:4b"


def send_request(prompt):

    messages = [
        {
            "role": "user",
            "content": prompt
        }
    ]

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
        print("Unable to connect to Ollama.")

    except Exception as e:
        print(f"Unexpected error: {e}")

    return None


def main():

    print("CHAIN OF THOUGHT EXPERIMENT")
    
    problem = input("Enter the problem: ").strip()

    if not problem:
        print("Problem cannot be empty.")
        return

    print("\n1. Direct Prompting")
    direct_response = send_request(
        DIRECT_PROMPT + problem
    )

    if direct_response is not None:
        print(direct_response)

    print("\n2. Chain of Thought Prompting")
    cot_response = send_request(
        COT_PROMPT + problem
    )

    if cot_response is not None:
        print(cot_response)


if __name__ == "__main__":
    main()