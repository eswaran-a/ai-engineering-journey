import json
import time
import urllib.request
import urllib.error

from cache import ResponseCache
from prompts import SYSTEM_PROMPT

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen3.5:4b"

cache = ResponseCache()

api_calls = 0


def ask_ollama(question):
    global api_calls

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": question}
    ]

    payload = {
        "model": MODEL,
        "messages": messages,
        "stream": False,
        "think": False
    }

    request = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        start = time.perf_counter()

        api_calls += 1

        with urllib.request.urlopen(request, timeout=180) as response:
            result = json.loads(response.read().decode("utf-8"))

        elapsed = time.perf_counter() - start

        return result["message"]["content"], elapsed

    except urllib.error.HTTPError as error:
        print(f"HTTP Error: {error.code}")
    except urllib.error.URLError:
        print("Unable to connect to Ollama.")
    except (KeyError, json.JSONDecodeError) as error:
        print(f"Invalid response: {error}")

    return None, 0


def get_answer(question):
    cache_key = f"{MODEL}:{SYSTEM_PROMPT}:{question}"

    cached_answer = cache.get(cache_key)

    if cached_answer is not None:
        print("\nCACHE HIT")
        return cached_answer, 0

    print("\nCACHE MISS - Calling Ollama")

    answer, elapsed = ask_ollama(question)

    if answer is not None:
        cache.set(cache_key, answer)

    return answer, elapsed


def main():
    print("PROMPT CACHING EXPERIMENT")

    while True:
        question = input("\nAsk a question (or type exit): ").strip()

        if question.lower() == "exit":
            break

        if not question:
            print("Question cannot be empty.")
            continue

        answer, elapsed = get_answer(question)

        if answer is not None:
            print("\nAnswer:")
            print(answer)
            print(f"\nResponse Time: {elapsed:.2f} seconds")

        print(f"Cache Size: {cache.size()}")
        print(f"Ollama API Calls: {api_calls}")

        print("Cache Statistics:", cache.stats())
        print(f"Cache Hit Rate: {cache.hit_rate():.2f}%")


if __name__ == "__main__":
    main()