# Day 12 – Multimodal Inputs

## Overview
Explored how LLMs process images alongside text using the OpenAI API.

## Experiments

### 1. Image Description
Sent an image of an open laptop and asked the model to describe its visible features and surroundings.

**Observation:** The model identified the laptop, keyboard, screen and surroundings. It acknowledged that small screen text was unreadable.

![Image Description](assets/screenshots/image-description.png)

### 2. Visual Question Answering
Asked five specific questions about the same image.

**Observation:** The model answered questions about the laptop's colour, keyboard and environment while acknowledging uncertainty about screen text.

![Visual Question Answering](assets/screenshots/visual-qa.png)

### 3. Structured Image Analysis
Combined image input with OpenAI Structured Outputs and Pydantic validation.

**Observation:** The model returned valid structured JSON containing the main object, colour, components, environment and text readability.

![Structured Image Analysis](assets/screenshots/structured-analysis.png)


## Technologies
- Python
- OpenAI Responses API
- Multimodal image inputs
- Base64 image encoding
- Pydantic
- JSON Schema

## Key Learnings
- LLMs can process images and text together.
- Visual Question Answering extracts specific information from images.
- Structured Outputs provide predictable response formats.
- Pydantic validates structured responses.
- Image processing contributes to input token usage.
- Structured output does not guarantee factual accuracy.

## Project Structure

```text
10-multimodal-inputs/
├── main.py
├── prompts.py
├── images/
│   └── sample.jpg
├── README.md
└── assets/
    └── screenshots/
```

## Run

Install dependencies:

```bash
pip install openai pydantic
```

Set your `OPENAI_API_KEY` environment variable, then run:

```bash
python main.py
```