# Day 8: Structured Outputs

## Overview
Implemented a Product Information Extractor using Ollama and Qwen 3.5. The application extracts product details from natural language and returns structured JSON validated with Pydantic.

## Learning Objectives
- Understand structured outputs.
- Generate JSON responses using Ollama.
- Parse JSON responses in Python.
- Generate JSON schemas using Pydantic.
- Validate LLM responses using Pydantic.
- Handle validation and parsing errors.

## Implementation

**Input:**
```text
I purchased 3 notebooks for 5 euros each.
```

**Output:**
```json
{
  "product": "notebooks",
  "quantity": 3,
  "unit_price": 5.0,
  "total_price": 15.0,
  "currency": "EUR"
}
```
![Structured Output](assets/screenshots/structured-output.png)

## Technologies
- Python
- Ollama
- Qwen 3.5 (4B)
- Pydantic

## Validation Experiments

| Test | Result |
|---|---|
| Valid product information | Accepted |
| Negative quantity | Rejected |
| Zero quantity | Rejected |
| Negative unit price | Rejected |
| Missing product value (`None`) | Rejected |

## Key Learnings
- Structured outputs make LLM responses machine-readable.
- JSON parsing converts response text into Python data.
- Pydantic validates data against defined schemas.
- `model_json_schema()` generates a JSON schema.
- `model_validate()` validates parsed data.
- Valid JSON does not necessarily mean valid application data.

## Conclusion
Successfully built a structured information extraction application using Ollama and Pydantic. Learned how to guide LLM responses with JSON schemas and validate the resulting data before using it in an application.