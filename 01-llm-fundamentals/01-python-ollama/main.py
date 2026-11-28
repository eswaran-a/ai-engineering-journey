import json
import urllib.request
import urllib.error

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen3.5:4b"
messages = []

def get_user_input():
    return input("You: ").strip()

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
        print(f"HTTP Error: {e.reason}")
    except urllib.error.URLError as e:
        print(f"Unable to connect to Ollama.")
        print(f"Please make sure Ollama is running and try again.")
    except Exception as e:
        print(f"An unexpected error occurred ({type(e).__name__}): {e}")
    

def main():
    print(f"Using {MODEL}. Type '/bye' to exit.\n")

    while True:
        user_input = get_user_input()

        if not user_input:
            print("Please enter a question.")
            continue

        if user_input.lower() == "/bye":
            break

        messages.append({ "role": "user", "content": user_input })

        llm_response = send_request(messages)

        if llm_response is not None:
            print("LLM Response:")
            print(llm_response)
            messages.append({"role": "assistant", "content": llm_response})
        else:
            messages.pop()
        


if __name__ == "__main__":
    main()
