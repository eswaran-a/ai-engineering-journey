# Day 6: Chain of Thought (CoT) Prompting

## Overview

Chain of Thought (CoT) is a prompting technique that encourages an LLM to break a problem into intermediate steps before providing the final answer.

In this exercise, I compared direct prompting with Chain of Thought prompting using Ollama and Python.

## Learning Objectives

- Understand Chain of Thought prompting.
- Compare direct prompting and step-by-step prompting.
- Understand how intermediate steps help explain problem-solving.
- Learn the impact of CoT on token consumption.

## Prompting Approaches

| Approach | Description |
|---|---|
| Direct Prompting | Asks the model to provide the answer directly. |
| Chain of Thought | Encourages the model to break the problem into intermediate steps. |

## Implementation

Built a Python application using the Ollama Chat API to compare both prompting approaches.

The application:
- Sends the same problem using direct prompting.
- Sends the problem again using CoT prompting.
- Displays both responses for comparison.
- Supports user-provided problems.

## Experiment

Tested two mathematical problems using both approaches.

| Problem | Expected Answer |
|---|---|
| 3 notebooks at €5 each and 2 pens at €3 each | €21 |
| A car travels at 60 km/hour for 3 hours | 180 km |

### Experiment Screenshots

**Direct Prompting**

![Direct Prompting](assets/screenshots/direct-prompting.png)

**Chain of Thought Prompting**

![Chain of Thought](assets/screenshots/chain-of-thought.png)

Replace the image filenames with your actual screenshot filenames.

## Key Learnings

- CoT encourages the model to break complex problems into smaller steps.
- Intermediate steps make explanations easier to follow and evaluate.
- CoT does not modify the model's trained weights.
- Step-by-step explanations do not guarantee correct answers.
- Longer responses increase token consumption.

## Technologies Used

- Python
- Ollama
- Qwen 3.5 4B
- Ollama Chat API

## Repository Structure

```text
04-chain-of-thought/
├── main.py
├── prompts.py
├── README.md
├── requirements.txt
└── assets/
    ├── diagrams/
    └── screenshots/
```

## Conclusion

This exercise helped me understand how Chain of Thought prompting encourages LLMs to produce intermediate steps when solving problems.

It also highlighted that a detailed explanation does not necessarily guarantee a correct answer.