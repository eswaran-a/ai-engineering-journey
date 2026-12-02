# Day 7: Reasoning Models

## Overview

Reasoning models are LLMs trained or optimized to handle complex problem-solving tasks.

In this exercise, I explored the thinking capability of Qwen 3.5 4B using Ollama and compared normal mode with thinking mode.

## Learning Objectives

- Understand reasoning models.
- Understand the difference between Chain of Thought prompting and reasoning models.
- Explore thinking mode using Ollama.
- Capture thinking content and final responses separately.
- Compare response time and token consumption.

## Normal Mode vs Thinking Mode

| Feature | Normal Mode | Thinking Mode |
|---|---|---|
| Thinking | Disabled | Enabled |
| Response style | More direct | More detailed |
| Response time | Generally lower | Generally higher |
| Token consumption | Generally lower | Generally higher |

## Implementation

Built a Python application using the Ollama Chat API.

The application:
- Accepts a problem from the user.
- Sends the problem with thinking disabled.
- Sends the same problem with thinking enabled.
- Captures thinking content and final responses.
- Measures response time and generated tokens.

## Experiment Results

Used Qwen 3.5 4B for two mathematical problems.

### Experiment 1

Problem: 4 notebooks at €8 each and 3 pens at €2 each.

Expected answer: €38.

| Metric | Normal Mode | Thinking Mode |
|---|---:|---:|
| Response Time | 10.08 sec | 95.13 sec |
| Generated Tokens | 65 | 811 |
| Correct Answer | Yes | Yes |

### Experiment 2

Problem: A car travels at 80 km/hour for 2.5 hours. Calculate the distance.

Expected answer: 200 km.

| Metric | Normal Mode | Thinking Mode |
|---|---:|---:|
| Response Time | 9.81 sec | 136.73 sec |
| Generated Tokens | 62 | 1190 |
| Correct Answer | Yes | Yes |

### Experiment Screenshots

**API Response**

![API Response](assets/screenshots/api-response.png)

**Normal Mode**

![Normal Mode](assets/screenshots/normal-mode.png)

**Thinking Mode**

![Thinking Mode](assets/screenshots/thinking-mode.png)

## Key Observations

- Thinking mode generated more tokens than normal mode.
- Thinking mode took considerably longer to respond.
- Both modes produced correct answers in the two experiments.
- Thinking mode provided more detailed explanations.
- More reasoning does not guarantee a more accurate answer.
- Simple questions may not require additional reasoning.

## Key Learnings

- Reasoning models are designed for complex problem-solving.
- Chain of Thought is a prompting technique, whereas reasoning models use specialized training or optimization.
- Thinking content and final responses can be exposed separately through the Ollama API.
- Reasoning can increase latency and token consumption.
- Model selection should depend on task complexity and application requirements.

## Technologies Used

- Python
- Ollama
- Qwen 3.5 4B
- Ollama Chat API

## Repository Structure

```text
05-reasoning-models/
├── main.py
├── prompts.py
├── README.md
├── requirements.txt
└── assets/
    ├── diagrams/
    └── screenshots/
```

## Conclusion

This exercise helped me understand reasoning models and explore the thinking capability of Qwen 3.5 4B.

The experiments demonstrated the trade-off between response time, token consumption and detailed explanations.

For simple queries, normal mode can be more efficient, while thinking mode can be considered for tasks requiring additional reasoning.