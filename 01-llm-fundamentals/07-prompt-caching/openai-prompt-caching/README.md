# Day 9 – OpenAI Prompt Caching

## Objective
Understand how LLM prompt caching works and demonstrate automatic prompt caching using the OpenAI API.

## Concepts Covered
- Prompt caching
- Reusable prompt prefixes
- Cacheable token thresholds
- Automatic cache creation
- Cached input tokens
- Cache-write tokens
- Cache retention
- Cache reuse across requests

## Implementation

Built a customer-support assistant using the OpenAI Responses API.

The application uses:
- A reusable system prompt containing company policies and support instructions.
- Different customer questions appended to the same prompt.
- API usage metadata to inspect cache creation and reuse.

## Experiment Results

| Metric | Request 1 | Request 2 | Request 3 |
|---|---:|---:|---:|
| Input tokens | 1,107 | 1,101 | 1,106 |
| Output tokens | 42 | 26 | 49 |
| Cached input tokens | 0 | 1,087 | 1,087 |
| Cache-write tokens | 1,104 | 11 | 16 |

![Request 1](assets/screenshots/first-request-cache-write.png)
![Request 2](assets/screenshots/second-request-cache-hit.png)
![Request 3](assets/screenshots/third-request-cache-hit.png)

### Observations

1. The first request created a cache entry.
2. The second request reused 1,087 cached input tokens.
3. The third request also reused 1,087 cached input tokens.
4. Different customer questions received different responses.
5. The reusable system prompt remained unchanged.

## Key Learnings

- Prompt caching reuses previously processed prompt prefixes.
- It does not store or reuse completed model responses.
- Changing the question does not necessarily invalidate the reusable prefix.
- Cached input usage can be inspected through API response metadata.
- Cache availability and retention are managed automatically by OpenAI.
- A cache hit is not guaranteed for every request.

## Technologies
- Python
- OpenAI Python SDK
- OpenAI Responses API
- GPT-6 Luna