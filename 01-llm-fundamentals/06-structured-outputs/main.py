import json
import urllib.request
import urllib.error

from schemas import ProductInfo
from prompts import SYSTEM_PROMPT

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen3.5:4b"


def extract_product_info(user_input):
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_input}
    ]

    payload = {
        "model": MODEL,
        "messages": messages,
        "format": ProductInfo.model_json_schema(),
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
        with urllib.request.urlopen(request, timeout=180) as response:
            result = json.loads(response.read().decode("utf-8"))

        response_text = result["message"]["content"]
        parsed_data = json.loads(response_text)

        product = ProductInfo.model_validate(parsed_data)

        return product

    except urllib.error.HTTPError as error:
        print(f"HTTP Error: {error.code} - {error.reason}")
    except urllib.error.URLError:
        print("Unable to connect to Ollama.")
    except (json.JSONDecodeError, KeyError) as error:
        print(f"Invalid JSON response: {error}")
    except ValueError as error:
        print(f"Validation error: {error}")
    except Exception as error:
        print(f"Unexpected error: {error}")

    return None


def main():
    print("PRODUCT INFORMATION EXTRACTOR")

    user_input = input("\nEnter product information: ").strip()

    if not user_input:
        print("Input cannot be empty.")
        return

    product = extract_product_info(user_input)

    if product:
        print("\nExtracted Product Information:")
        print(product.model_dump_json(indent=2))


if __name__ == "__main__":
    main()