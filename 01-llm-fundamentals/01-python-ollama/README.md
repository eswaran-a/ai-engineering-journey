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

The current implementation is intentionally simple and focuses on understanding API communication.

Potential improvements include:

- Introduce asynchronous HTTP communication.
- Implement streaming responses.
- Add request timeouts.
- Implement retry mechanisms with exponential backoff.
- Separate configuration from application logic.
- Introduce structured logging.
- Add unit tests.
- Build a FastAPI backend around the LLM service.
- Introduce conversation persistence.

These improvements will be explored as we progress through the backend engineering and AI system design tracks.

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