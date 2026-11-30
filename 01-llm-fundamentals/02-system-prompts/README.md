# Day 4: System Prompts

## Overview

This exercise explores **System Prompts** and how they influence the behaviour, response style, and level of detail of a Large Language Model (LLM).

The same user question can produce different answers depending on the instructions provided through the system prompt.

The goal of this exercise is to understand how system prompts work and experiment with different instructions using a locally running LLM through Ollama.

## Learning Objectives

By completing this exercise, I learned:

- What system prompts are.
- How system prompts influence LLM responses.
- The difference between system, user, and assistant message roles.
- How to define different system prompts for different use cases.
- How to compare LLM responses using different system prompts.
- Why system prompts are important when building AI applications.

## 1. What Is a System Prompt?

A system prompt is an instruction provided to an LLM to guide how it should behave throughout a conversation.

It establishes the model's role, behaviour, response style, and other instructions.

For example, the same LLM can behave as:
- A general-purpose assistant.
- A beginner-friendly programming tutor.
- A senior software engineer.
- An AI engineering tutor.

The model does not need to be retrained to change its behaviour. We can influence its responses by changing the instructions supplied in the system message.

## 2. Understanding Message Roles

In a typical chat interaction, messages have different roles.

| Role | Purpose |
|---|---|
| System | Defines the model's behaviour and instructions. |
| User | Contains the user's question or input. |
| Assistant | Contains the model's response. |

Example:

```python
messages = [
    {
        "role": "system",
        "content": "You are a beginner-friendly Python tutor."
    },
    {
        "role": "user",
        "content": "What is a Python decorator?"
    }
]
```

The system message guides the model to explain the concept as a beginner-friendly tutor.

## 3. System Prompt Experiment

### Experiment Setup

- **LLM Runtime:** Ollama
- **Model:** qwen3.5:4b
- **Programming Language:** Python
- **API:** Ollama Chat API
- **Experiment:** Compare responses using different system prompts.

### System Prompts Used

I experimented with three different response styles.

**1. Default Assistant**

A general-purpose assistant without additional role-specific instructions.

**2. Beginner Python Tutor**

Instructions focused on:
- Explaining concepts using simple language.
- Providing easy-to-understand examples.
- Avoiding unnecessary technical jargon.
- Making concepts accessible to beginners.

**3. Senior Python Engineer**

Instructions focused on:
- Providing deeper technical explanations.
- Including practical implementation examples.
- Discussing engineering trade-offs.
- Explaining common mistakes and production considerations.

## 4. Experiment Questions

I used the following three questions to compare the responses.

| No. | Question | Purpose |
|---|---|---|
| 1 | What is a Python decorator? Explain with an example. | Compare explanations of a programming concept. |
| 2 | Difference between list and tuple in Python? | Compare explanations of technical differences. |
| 3 | Explain how Python handles memory management. | Compare the depth of technical explanations. |

## 5. Experiment Observations

### Question 1: What is a Python decorator?

| System Prompt | Observation |
|---|---|
| Default Assistant | Explained decorators, syntax, usage, how to create a decorator, and included examples. |
| Beginner Tutor | Started with theory, followed by a basic example, explanation of why decorators are useful, and practical tips. |
| Senior Engineer | Provided basic and advanced examples, use cases, patterns, engineering mistakes, and when to use or avoid decorators. |

### Question 2: Difference between list and tuple in Python?

| System Prompt | Observation |
|---|---|
| Default Assistant | Explained the differences, purposes, examples, and when to choose each. |
| Beginner Tutor | Used a real-world analogy, simple examples, and practical guidance on when to use lists or tuples. |
| Senior Engineer | Explained technical differences, use cases, trade-offs, and common engineering mistakes. |

### Question 3: Explain how Python handles memory management.

| System Prompt | Observation |
|---|---|
| Default Assistant | Explained memory management techniques using relatively simple explanations and examples. |
| Beginner Tutor | Used an analogy, practical examples, best practices, and key takeaways. |
| Senior Engineer | Provided more detailed explanations, technical examples, and production-related use cases. |

## 6. Key Findings

The experiment demonstrated that system prompts can significantly influence how an LLM presents information.

Key observations:

1. **Same model, different behaviour:** The underlying model remained the same, but its responses changed based on the instructions.
2. **Role-based behaviour:** Defining a specific role helped guide the model's response style.
3. **Level of detail:** Instructions influenced how much technical detail the model included.
4. **Audience-specific responses:** The same concept could be explained differently for beginners and experienced engineers.
5. **No model retraining required:** Changing the system prompt was sufficient to influence the response.

## 7. Technical Understanding

A system prompt does not modify the model's trained weights.

Instead, it is included as part of the input context supplied to the model during inference.

The model processes the system instructions along with the conversation messages when generating its response.

Conceptually:

```text
        System Prompt
              |
              v
        User Question
              |
              v
       Conversation Context
              |
              v
          LLM Model
              |
              v
       Generated Response
```

System prompts consume tokens and therefore contribute to the model's context-window usage.

**Important limitation:** System prompts guide model behaviour, but they do not guarantee that the model will always follow instructions. They should not be treated as a security boundary.

## 8. Practical Applications

System prompts are useful when building:

- AI customer support assistants.
- Programming tutors.
- Technical documentation assistants.
- Coding assistants.
- Domain-specific AI applications.
- AI-powered knowledge assistants.

They help create consistent, purpose-specific interactions without requiring a separate model for every role.

## 9. Limitations

- System prompts do not guarantee correct responses.
- Long system prompts consume context-window tokens.
- Models may interpret instructions differently.
- System prompts alone cannot prevent prompt injection or guarantee application security.
- Response quality still depends on the underlying model.

## 10. Key Takeaways

Through this exercise, I understood that:

- System prompts define the intended behaviour of an LLM.
- Different instructions can produce different response styles from the same model.
- Message roles help structure conversations.
- System prompts are useful for building specialized AI applications.
- System prompts influence inference, not model training.
- System prompts are instructions, not security controls.

## 11. Next Steps

The next concept in the LLM fundamentals track is **Few-shot Prompting**, where I will explore how examples included in the prompt can guide an LLM to produce the desired output.

## 12. Repository Structure

```text
02-system-prompts/
│
├── main.py
├── prompts.py
├── README.md
│
└── assets/
    ├── diagrams/
    └── screenshots/
```

## Conclusion

This exercise helped me understand how system prompts influence LLM behaviour and how the same model can be adapted for different audiences and use cases.

This is an important foundation for building AI applications where the model needs to follow a defined role and provide consistent, context-appropriate responses.