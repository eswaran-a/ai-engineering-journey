import json
import time
import urllib.request
import urllib.error

from prompts import NORMAL_PROMPT, REASONING_PROMPT

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen3.5:4b"


def send_request(prompt, think):

    messages = [
        {
            "role": "user",
            "content": prompt
        }
    ]

    data = json.dumps({
        "model": MODEL,
        "messages": messages,
        "think": think,
        "stream": False
    }).encode("utf-8")

    request = urllib.request.Request(
        OLLAMA_URL,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        start_time = time.perf_counter()

        with urllib.request.urlopen(request, timeout=180) as response:
            result = json.loads(response.read().decode("utf-8"))

        elapsed_time = time.perf_counter() - start_time

        message = result["message"]

        return {
            "thinking": message.get("thinking", ""),
            "content": message.get("content", ""),
            "duration": elapsed_time,
            "prompt_tokens": result.get("prompt_eval_count", 0),
            "generated_tokens": result.get("eval_count", 0)
        }

    except urllib.error.HTTPError as e:
        print(f"HTTP Error: {e.code} - {e.reason}")

    except urllib.error.URLError:
        print("Unable to connect to Ollama.")

    except Exception as e:
        print(f"Unexpected error: {e}")

    return None


def main():

    print("REASONING MODE EXPERIMENT")

    problem = input("\nEnter your problem: ").strip()

    if not problem:
        print("Problem cannot be empty.")
        return

    print("\n--- NORMAL MODE ---")

    normal_result = send_request(
        NORMAL_PROMPT + problem,
        think=False
    )

    if normal_result:
        print("\nFinal Answer:")
        print(normal_result["content"])

        print(f"\nResponse Time: {normal_result['duration']:.2f} seconds")
        print(f"Generated Tokens: {normal_result['generated_tokens']}")

    print("\n--- THINKING MODE ---")

    reasoning_result = send_request(
        REASONING_PROMPT + problem,
        think=True
    )

    if reasoning_result:
        print("\nThinking Content:")
        print(reasoning_result["thinking"])

        print("\nFinal Answer:")
        print(reasoning_result["content"])

        print(f"\nResponse Time: {reasoning_result['duration']:.2f} seconds")
        print(f"Generated Tokens: {reasoning_result['generated_tokens']}")


if __name__ == "__main__":
    main()