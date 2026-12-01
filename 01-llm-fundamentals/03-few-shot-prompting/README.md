# Day 5: Few-shot Prompting

## Overview

Few-shot prompting is a technique where we provide a Large Language Model (LLM) with a few input-output examples before asking it to perform a task.

In this exercise, I explored zero-shot, one-shot and few-shot prompting using Ollama and Python to build a sentiment classification application.

## Learning Objectives

- Understand zero-shot, one-shot and few-shot prompting.
- Learn how examples influence LLM responses.
- Implement few-shot prompting using Ollama's Chat API.
- Compare different prompting techniques.
- Understand the impact of examples on token consumption.

## Prompting Techniques

| Technique | Description |
|---|---|
| Zero-shot | Instructions without examples. |
| One-shot | Instructions with one example. |
| Few-shot | Instructions with multiple examples. |

## Implementation

Built a Python application using the Ollama API to classify customer feedback into sentiment categories.

The application supports:
- Zero-shot prompting
- One-shot prompting
- Few-shot prompting

Examples are stored separately in `examples.py` and passed to the model as part of the conversation context.

## Experiment: Sentiment Classification

Tested different customer feedback scenarios to observe how the model classified sentiment.

The initial categories were:
- Positive
- Negative
- Neutral

As an additional challenge, I introduced a fourth category:

- Mixed

Example:

```text
Feedback: The product is excellent, but the delivery was very late.
Expected sentiment: Mixed
```

### Experiment Screenshots

**1. Zero-shot prompting**

![Zero-shot experiment](assets/screenshots/zero-shot.png)

**2. One-shot prompting**

![One-shot experiment](assets/screenshots/one-shot.png)

**3. Few-shot prompting**

![Few-shot experiment](assets/screenshots/few-shot.png)


## Key Learnings

- Zero-shot prompting relies on instructions without examples.
- Few-shot prompting provides examples to demonstrate the expected behaviour.
- Examples help the model understand input-output patterns.
- Relevant and diverse examples are more useful than repetitive examples.
- Adding examples increases token consumption because they become part of the input context.
- Few-shot prompting does not modify the model's trained weights.

## Technologies Used

- Python
- Ollama
- Qwen 3.5 4B
- Ollama Chat API

## Repository Structure

```text
03-few-shot-prompting/
├── main.py
├── examples.py
├── README.md
├── requirements.txt
└── assets/
    ├── diagrams/
    └── screenshots/
        ├── zero-shot.png
        ├── one-shot.png
        └── few-shot.png
```

## Conclusion

This exercise helped me understand how examples can guide an LLM's responses through in-context learning. I also explored how different prompting techniques affect sentiment classification and extended the application to handle mixed sentiment.