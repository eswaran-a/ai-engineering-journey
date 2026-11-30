# Python Integration with Ollama: Building a Local LLM Application

## 1. Overview

This project demonstrates how to communicate with a locally running Large Language Model (LLM) using Python and the Ollama REST API.

The objective is to understand how an application communicates with an LLM through HTTP requests, processes responses, maintains conversation history, and handles connection failures.

Instead of using an external API provider, this implementation uses a locally hosted model through Ollama.

**Model:** Qwen 3.5 4B  
**Runtime:** Ollama  
**Programming Language:** Python 3.14  
**Communication:** HTTP REST API  
**API Endpoint:** `http://localhost:11434/api/chat`

## 2. Learning Objectives

Through this implementation, the following concepts are explored:

- Understanding APIs and REST endpoints.
- Understanding HTTP request and response cycles.
- Understanding HTTP POST requests.
- Understanding JSON serialization and deserialization.
- Communicating with an LLM through Python.
- Understanding synchronous API communication.
- Maintaining conversation history.
- Handling API connection failures.
- Understanding local LLM inference architecture.

## 3. Architecture

The application uses Ollama as a common inference service.

Python applications communicate with Ollama through its REST API rather than directly loading and executing the model.

```text
             User
               |
               v
       Python Application
               |
               v
        HTTP POST Request
               |
               v
          Ollama API
               |
               v
          Qwen 3.5 4B
               |
               v
        Model Inference
               |
               v
       Generated Response
               |
               v
          Ollama API
               |
               v
       Python Application
               |
               v
             User
```

### Architecture Components

**Python Application**

Responsible for accepting user input, constructing HTTP requests, communicating with Ollama, processing responses, and maintaining conversation history.

**Ollama**

Acts as the local model runtime. It loads the model into memory, manages inference execution, and exposes an HTTP API.

**Qwen 3.5 4B**

The language model responsible for processing prompts and generating responses.

**HTTP REST API**

Provides the communication interface between the Python application and Ollama.

## 4. Understanding the Key Concepts

### 4.1 What is an API?

An Application Programming Interface (API) is an interface that allows different software applications or services to communicate with each other.

In this implementation, Python communicates with Ollama through its API.

### 4.2 What is an Endpoint?

An endpoint is a specific API address through which an application accesses an operation.

Ollama exposes several endpoints.

For example:

| Endpoint | HTTP Method | Purpose |
|---|---|---|
| `/api/chat` | POST | Generate conversational responses |
| `/api/generate` | POST | Generate text completions |
| `/api/tags` | GET | List locally available models |
| `/api/ps` | GET | List models currently loaded in memory |

### 4.3 HTTP Methods

HTTP methods define the intended operation of a request.

| Method | Purpose |
|---|---|
| GET | Retrieve information |
| POST | Submit information for processing |
| PUT | Replace a resource |
| PATCH | Partially update a resource |
| DELETE | Remove a resource |

This implementation uses POST because we submit a prompt to Ollama for processing.

### 4.4 JSON Serialization

Python dictionaries are converted into JSON before being transmitted through HTTP.

Example Python dictionary:

```python
payload = {
    "model": "qwen3.5:4b",
    "stream": False
}
```

JSON representation:

```json
{
    "model": "qwen3.5:4b",
    "stream": false
}
```

Serialization converts Python objects into a transferable representation.

Deserialization converts the received JSON response back into Python objects.

### 4.5 Synchronous Communication

The application currently uses synchronous HTTP communication.

This means Python waits for Ollama to finish processing and return the response before continuing execution.

This is simple to implement and understand, but it can become a bottleneck when handling multiple concurrent requests.

Asynchronous programming and streaming will be explored separately.

### 4.6 Streaming vs Non-streaming Responses

Ollama supports streaming and non-streaming responses.

| Feature | Streaming | Non-streaming |
|---|---|---|
| Configuration | `stream: true` | `stream: false` |
| Response | Progressive chunks | Completed response |
| User experience | Faster initial feedback | Waits for completion |
| Processing | Multiple response events | Single completed response |

Streaming is particularly useful for chat applications because users can see generated text as it becomes available.

## 5. Implementation Details

The application uses Python's built-in libraries.

### Libraries

| Library | Purpose |
|---|---|
| `json` | JSON serialization and deserialization |
| `urllib.request` | Construct and send HTTP requests |
| `urllib.error` | Handle HTTP and connection-related errors |

No third-party Python packages are required.

### Request Structure

The application sends a request containing:

```json
{
    "model": "qwen3.5:4b",
    "messages": [
        {
            "role": "user",
            "content": "Explain what an LLM is."
        }
    ],
    "stream": false
}
```

### Conversation History

The application maintains conversation history using a list of messages.

Each message contains:

- `role`: Identifies the message sender.
- `content`: Contains the message text.

Example:

```python
messages = [
    {
        "role": "user",
        "content": "My name is Alex."
    },
    {
        "role": "assistant",
        "content": "Nice to meet you, Alex."
    },
    {
        "role": "user",
        "content": "What is my name?"
    }
]
```

The complete conversation history is sent with subsequent requests, allowing the model to use previous messages as context.

### Error Handling

The application handles connection failures when Ollama is unavailable.

Instead of exposing an unhandled exception and terminating unexpectedly, the application displays a meaningful error message.

This introduces an important production engineering principle: external service failures should be handled gracefully.

## 6. Prerequisites

Before running the application, ensure the following are installed:

- Python 3.11 or later.
- Ollama.
- A locally downloaded Qwen model.

The implementation was developed using Python 3.14.2.

Ollama must be running before executing the application.

## 7. Running the Application

### Step 1: Start Ollama

Ensure Ollama is running.

Check available models:

```powershell
ollama list
```

Run the model:

```powershell
ollama run qwen3.5:4b --think=false
```

Check currently loaded models:

```powershell
ollama ps
```

To stop the model:
```powershell
ollama stop qwen3.5:4b
```


### Step 2: Run the Python application

Navigate to the project directory:

```powershell
cd 01-llm-fundamentals/01-python-ollama
```

Execute:

```powershell
python main.py
```

### Step 3: Interact with the application

Enter a question when prompted.

The application sends the question to Ollama and displays the generated response.

Continue asking questions to test conversation history.

## 8. Experiments Performed

The following experiments were conducted:

1. Sending a predefined prompt to Ollama.
2. Accepting dynamic user input.
3. Maintaining conversation history.
4. Asking questions that depend on previous messages.
5. Stopping Ollama and testing connection error handling.
6. Observing synchronous request and response behaviour.

### Application Execution

![Conversation Example](assets/screenshots/conversation-example.png)

![Error Handling Example](assets/screenshots/error-handling.png)

![System Prompting Example](assets/screenshots/system-prompt-experiment.png)

## System Prompt Comparison

### Experiment Objective

Understand how different system prompts influence the response style, technical depth, explanation structure and practical relevance of an LLM.

**Model:** Qwen 3.5 4B  
**Runtime:** Ollama

### Observations

| Question | Default Assistant | Beginner Python Tutor | Senior Python Engineer |
|---|---|---|---|
| What is a Python decorator? | Explained decorators, syntax, usage, implementation, use cases and advanced examples. Included a recap and benefits. | Explained concepts theoretically first, followed by basic examples, reasons for using decorators and practical tips. | Provided comprehensive technical explanations, basic and advanced examples, common patterns, engineering mistakes, when to use and when not to use decorators. |
| What is the difference between a list and a tuple in Python? | Explained differences, purposes and use cases with simple examples. | Used real-world analogies, simple examples and practical guidance on when to use each. | Explained technical differences, use cases, trade-offs and common engineering mistakes. |
| Explain how Python handles memory management. | Explained memory management techniques in simple terms with examples. | Used real-world analogies and practical examples, followed by best practices and key takeaways. | Explained memory management techniques in detail, including examples and production use cases. |

### Key Observations

1. **Default Assistant:** Provides balanced explanations with a mixture of theory, examples and practical information.
2. **Beginner Python Tutor:** Prioritizes simplicity, analogies and progressive explanations to make concepts easier to understand.
3. **Senior Python Engineer:** Provides greater technical depth, discusses trade-offs and emphasizes engineering practices.

### Conclusion

System prompts significantly influence how an LLM structures and presents its responses.

The same model can adapt its explanation style, technical depth and presentation based on the instructions provided.

However, system prompts do not change the model's trained weights or automatically increase its underlying knowledge.

The experiment demonstrates how system prompts can be used to tailor an LLM for different audiences and application requirements.


## 9. Engineering Observations

### Model and Runtime Separation

The model and inference runtime are separate components.

Qwen provides the trained model, while Ollama provides the runtime required to load and execute it.

### Centralized Model Serving

Multiple applications can communicate with a common Ollama service.

This avoids independently loading the same model for every application.

### Model Abstraction

Applications communicate through an API instead of directly interacting with model internals.

This provides an abstraction boundary that can simplify model replacement and infrastructure changes.

However, complete model interchangeability is not guaranteed because different models may support different capabilities and response formats.

### Resource Consumption

Running an LLM locally requires system resources.

Model weights, inference execution, context length, and KV cache contribute to memory consumption.

Model selection must consider available hardware and application requirements.

## 10. Limitations and Future Improvements

The current implementation focuses on understanding the fundamentals of communicating with a locally hosted LLM through HTTP APIs.

Although the application supports basic conversational interactions, several limitations exist that need to be addressed when evolving it into a production-ready application.

### 10.1 In-memory Conversation History

**Current Implementation:**

Conversation history is maintained using a Python list in application memory.

**Limitations:**

- Conversation history is lost when the application terminates.
- Conversations cannot be restored after restarting the application.
- There is no persistent storage mechanism.
- Conversation history grows with every interaction.

**Future Improvements:**

- Introduce persistent conversation storage using PostgreSQL.
- Implement conversation identifiers.
- Support retrieving previous conversations.
- Introduce conversation history management and context-window limits.

### 10.2 Synchronous API Communication

**Current Implementation:**

The application uses synchronous HTTP communication through Python's `urllib` library.

**Limitations:**

- The application waits until Ollama completes inference.
- Other operations cannot proceed within the same synchronous execution flow while waiting for the response.
- Handling multiple concurrent users would require additional architectural considerations.

**Future Improvements:**

- Explore asynchronous programming using `async` and `await`.
- Introduce asynchronous HTTP clients.
- Explore concurrent request handling.
- Implement streaming responses for progressive output generation.

### 10.3 No Explicit Request Timeout

**Current Implementation:**

The application communicates with Ollama through HTTP requests.

**Limitations:**

- Without an explicit timeout, requests may wait longer than intended.
- An unresponsive inference service can affect application responsiveness.

**Future Improvements:**

- Configure appropriate connection and response timeouts.
- Introduce timeout-specific exception handling.
- Implement controlled retries where appropriate.

### 10.4 Basic Error Handling

**Current Implementation:**

The application handles connection failures when Ollama is unavailable.

**Limitations:**

- Error handling is limited to basic connection failures.
- There is no dedicated retry mechanism.
- HTTP errors and model inference errors are not handled through a comprehensive error-handling strategy.

**Future Improvements:**

- Introduce structured exception handling.
- Handle HTTP status errors.
- Implement retry mechanisms with exponential backoff.
- Add meaningful application-level error messages.
- Introduce structured logging.

### 10.5 No Conversation Persistence or Multi-user Support

**Current Implementation:**

The application runs as a single-user terminal-based application.

**Limitations:**

- No user authentication.
- No separation of conversations between users.
- No conversation ownership or access control.
- No support for multiple independent user sessions.

**Future Improvements:**

- Introduce a FastAPI backend.
- Implement user authentication and authorization.
- Introduce session and conversation management.
- Store conversations in a database.
- Implement appropriate access controls.

### 10.6 No Context Window Management

**Current Implementation:**

The application sends the complete conversation history with every subsequent request.

**Limitations:**

- Conversation history continuously increases.
- Large conversations consume more tokens.
- Long conversations can eventually exceed the model's context window.
- Increasing context length can increase computational and memory requirements.

**Future Improvements:**

- Introduce conversation history limits.
- Explore sliding-window context management.
- Implement conversation summarization.
- Explore context compaction strategies.

### 10.7 Local Model Resource Constraints

**Current Implementation:**

The application uses a locally hosted Qwen 3.5 4B model through Ollama.

**Limitations:**

- Model inference consumes local system memory.
- Response generation speed depends on available hardware.
- Larger models may exceed available memory.
- Model capabilities and response quality vary.

**Future Improvements:**

- Experiment with different model sizes.
- Compare quantized models.
- Measure inference latency and memory consumption.
- Explore model routing and cloud-based inference when necessary.

### 10.8 No Automated Testing

**Current Implementation:**

The application has been tested through manual execution and experimentation.

**Limitations:**

- There are no automated unit tests.
- Behaviour changes may introduce regressions.
- Error-handling scenarios are not automatically validated.

**Future Improvements:**

- Introduce Pytest.
- Write unit tests for individual functions.
- Mock Ollama API responses.
- Test connection failures and HTTP errors.
- Introduce integration tests.

### Summary

The current implementation intentionally prioritizes understanding the fundamentals of LLM integration over production-level complexity.

These limitations provide opportunities to introduce additional engineering concepts throughout the learning journey.

Rather than implementing everything immediately, each improvement will be addressed when its corresponding concept is covered in the curriculum.

## 11. Key Takeaways

Through this implementation, I learned how to:

- Communicate with a local LLM using HTTP.
- Use Ollama as a centralized inference service.
- Construct HTTP POST requests using Python.
- Serialize and deserialize JSON.
- Process model responses.
- Maintain conversational context.
- Handle external service connection failures.

Most importantly, I now understand the basic communication architecture behind a Python application interacting with a locally hosted LLM.

## 12. References

- [Ollama Official Documentation](https://docs.ollama.com/)
- [Ollama API Documentation](https://docs.ollama.com/api)
- [Python urllib Documentation](https://docs.python.org/3/library/urllib.request.html)
- [Python JSON Documentation](https://docs.python.org/3/library/json.html)
- [HTTP Semantics - RFC 9110](https://www.rfc-editor.org/rfc/rfc9110)

---

**Learning Journey:** AI Engineering  
**Phase:** LLM Fundamentals  
**Day:** 3  
**Project:** Python Integration with Ollama  
**Status:** Completed