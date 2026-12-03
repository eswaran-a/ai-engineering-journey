import json
import time
import urllib.request
import urllib.error

from experiment_prompts import SYSTEM_PROMPT, QUESTIONS

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen3.5:4b"


def send_request(question):
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": question}
    ]

    payload = {
        "model": MODEL,
        "messages": messages,
        "stream": False,
        "think": False,
        "keep_alive": "10m"
    }

    request = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        start = time.perf_counter()

        with urllib.request.urlopen(request, timeout=180) as response:
            result = json.loads(response.read().decode("utf-8"))

        elapsed = time.perf_counter() - start

        return {
            "answer": result["message"]["content"],
            "total_time": elapsed,
            "load_duration": result.get("load_duration", 0) / 1e9,
            "prompt_tokens": result.get("prompt_eval_count", 0),
            "prompt_duration": result.get("prompt_eval_duration", 0) / 1e9,
            "generated_tokens": result.get("eval_count", 0),
            "generation_duration": result.get("eval_duration", 0) / 1e9
        }

    except urllib.error.HTTPError as error:
        print(f"HTTP Error: {error.code} - {error.reason}")
    except urllib.error.URLError:
        print("Unable to connect to Ollama.")
    except Exception as error:
        print(f"Unexpected error: {error}")

    return None


def main():
    print("OLLAMA PROMPT PREFIX EXPERIMENT")

    for index, question in enumerate(QUESTIONS, start=1):
        print(f"\n--- REQUEST {index} ---")
        print(f"Question: {question}")

        result = send_request(question)

        if result is None:
            continue

        print("\nAnswer:")
        print(result["answer"])

        print("\nPerformance Metrics:")
        print(f"Total time: {result['total_time']:.2f} seconds")
        print(f"Model load time: {result['load_duration']:.4f} seconds")
        print(f"Prompt tokens evaluated: {result['prompt_tokens']}")
        print(f"Prompt evaluation time: {result['prompt_duration']:.4f} seconds")
        print(f"Generated tokens: {result['generated_tokens']}")
        print(f"Generation time: {result['generation_duration']:.2f} seconds")


if __name__ == "__main__":
    main()