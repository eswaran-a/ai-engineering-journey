import base64
import mimetypes
from pathlib import Path
from pydantic import BaseModel, Field, ConfigDict
from openai import OpenAI
from prompts import IMAGE_DESCRIPTION_PROMPT, VISUAL_QA_PROMPT, STRUCTURED_IMAGE_PROMPT

MODEL = "gpt-6-luna"
IMAGE_PATH = Path("images/sample.jpg")

client = OpenAI()

class ImageAnalysis(BaseModel):
    model_config = ConfigDict(extra="forbid")
    main_object: str = Field(description="Main object in the image")
    colour: str = Field(description="Visible colour of the object")
    components: list[str] = Field(description="Visible components")
    environment: str = Field(description="Surrounding environment")
    text_readable: bool = Field(
        description="Whether visible text can be read reliably"
    )

def encode_image(image_path):
    if not image_path.exists():
        raise FileNotFoundError(
            f"Image not found: {image_path}"
        )

    mime_type, _ = mimetypes.guess_type(image_path)

    if mime_type not in {
        "image/jpeg",
        "image/png",
        "image/webp",
        "image/gif"
    }:
        raise ValueError("Unsupported image format.")

    with open(image_path, "rb") as image_file:
        encoded_image = base64.b64encode(
            image_file.read()
        ).decode("utf-8")

    return f"data:{mime_type};base64,{encoded_image}"


def query_image(name, prompt):
    image_data = encode_image(IMAGE_PATH)

    print(f"Sending image for {name}...")

    text = {}
    if name == "Structured Image Analysis":
        text={
                "format": {
                    "type": "json_schema",
                    "name": "image_analysis",
                    "strict": True,
                    "schema": ImageAnalysis.model_json_schema()
                }
            }

    response = client.responses.create(
        model=MODEL,
        input=[{
            "role": "user",
            "content": [
                {
                    "type": "input_text",
                    "text": prompt
                },
                {
                    "type": "input_image",
                    "image_url": image_data,
                    "detail": "high"
                }
            ]
        }],
        text=text,
        max_output_tokens=450
    )

    print(f"\n{name}")
    print("-------------------------")
    if name == "Structured Image Analysis":
        analysis = ImageAnalysis.model_validate_json(response.output_text)
        print(analysis.model_dump_json(indent=4))
    else:
        print(response.output_text)

    print("\nTOKEN USAGE")
    print("Input tokens:", response.usage.input_tokens)
    print("Output tokens:", response.usage.output_tokens)
    print("Total tokens:", response.usage.total_tokens)
    print("Response status:", response.status)


SYSTEM_PROMPTS = {
    "1": ("Image Description", IMAGE_DESCRIPTION_PROMPT),
    "2": ("Visual Question Answering", VISUAL_QA_PROMPT),
    "3": ("Structured Image Analysis", STRUCTURED_IMAGE_PROMPT)
}

def select_prompt():
    print("\nSelect MultiModal Experiment:")
    print("1. Image Description")
    print("2. Visual QA")
    print("3. Structured Image Analysis")

    choice = input("Choose an option: ").strip()

    return SYSTEM_PROMPTS.get(
        choice,
        ("Image Description", IMAGE_DESCRIPTION_PROMPT)
    )

if __name__ == "__main__":
    try:
        name, selected_prompt = select_prompt()
        query_image(name, selected_prompt)
    except (FileNotFoundError, ValueError) as error:
        print("Error:", error)