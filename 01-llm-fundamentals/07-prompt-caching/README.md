# Day 9: Prompt Caching

## Overview
Explored application-level response caching and LLM prompt-prefix caching using Python, Ollama and Qwen 3.5 (4B).

## Learning Objectives
- Understand response caching and prompt caching.
- Implement an in-memory response cache.
- Measure cache hits, misses and hit rate.
- Understand KV-cache reuse during LLM inference.
- Investigate model residency and prompt evaluation metrics.

## Part 1: Application-Level Response Caching

Implemented a Python `ResponseCache` class using dictionaries.

Features:
- Store and retrieve responses.
- Track cache hits and misses.
- Calculate cache hit rate.
- Track cache size.

### Experiment Results

| Request | Cache Status | Ollama API Calls |
|---|---|---:|
| Tokenization (first) | MISS | 1 |
| Tokenization (repeat) | HIT | 1 |
| Transformer | MISS | 2 |

![Cache Miss](assets/screenshots/cache-miss-1.png)
![Cache Hit](assets/screenshots/cache-hit.png)
![Cache Miss](assets/screenshots/cache-miss-2.png)


### Cache Statistics

| Metric | Result |
|---|---:|
| Total Requests | 3 |
| Cache Hits | 1 |
| Cache Misses | 2 |
| Cache Hit Rate | 33.33% |
| Cache Size | 2 |
| Ollama API Calls | 2 |

## Part 2: LLM Prompt Caching

Investigated Ollama's automatic prompt-prefix reuse through its inference runtime.

Used a shared system prompt with three different questions.

### Experiment Results

| Metric | Request 1 | Request 2 | Request 3 |
|---|---:|---:|---:|
| Model Load Time | 5.876 s | 0.008 s | 0.005 s |
| Prompt Tokens | 114 | 115 | 114 |
| Prompt Evaluation | 1.299 s | 1.258 s | 1.252 s |
| Generation Time | 73.87 s | 97.02 s | 131.90 s |

### Observations
- `keep_alive` kept the model loaded between requests.
- All requests used the same system prompt.
- Prompt evaluation times were similar.
- The experiment did not conclusively verify KV-cache reuse.
- Generation time increased as the model generated more tokens.

## Key Learnings
- Response caching avoids repeated LLM inference for identical requests.
- Prompt caching reuses eligible previously computed prompt-prefix state.
- KV cache stores attention-related Key and Value tensors.
- Model residency avoids repeated model loading.
- `keep_alive` controls how long a model remains loaded.
- Cache keys must account for relevant model and prompt settings.
- Performance measurements must distinguish model loading, prompt evaluation and token generation.

## Technologies
- Python
- Ollama
- Qwen 3.5 (4B)

## Conclusion
Implemented an application-level response cache and investigated model-level prompt caching. Learned how response caching, KV-cache reuse and model residency differ, along with the importance of measuring each performance component independently.