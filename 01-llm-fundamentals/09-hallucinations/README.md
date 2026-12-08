# Day 11 – Hallucinations

## Objective
Understand why LLMs hallucinate and explore techniques to reduce unsupported or fabricated responses.

## Concepts Covered
- LLM hallucinations
- Factual inaccuracies
- False assumptions
- Uncertainty prompting
- Grounded generation
- Context-based responses
- Limitations of prompt-based guardrails

## Experiments

### Experiment 1 – Unknown Information
Compared direct prompting with explicit uncertainty instructions.

**Observation:** Both approaches acknowledged uncertainty. The uncertainty instruction produced a shorter, more direct response.

![Unknown Information](assets/screenshots/experiment-1.png)

### Experiment 2 – False Assumptions
Tested whether the model would accept an incorrect historical premise.

**Observation:** The model challenged the false premise and correctly identified the photoelectric effect as the basis of Einstein's Nobel Prize.

![False Assumptions](assets/screenshots/experiment-2.png)

### Experiment 3 – Grounded Answers
Compared an unrestricted answer with an answer based on supplied company return policies.

**Observation:** The grounded response stayed within the supplied policy, while the ungrounded response introduced general information and possible exceptions.

![Grounded Answers](assets/screenshots/experiment-3.png)

## Key Learnings

1. LLMs can generate convincing but incorrect information.
2. Ambiguous prompts and knowledge limitations can contribute to hallucinations.
3. Explicit uncertainty instructions can encourage cautious responses but cannot guarantee accuracy.
4. False assumptions should be identified before answering.
5. Grounding provides relevant information for more reliable responses.
6. Grounded generation does not completely eliminate hallucinations.

## Technologies
- Python
- OpenAI Python SDK
- OpenAI Responses API
- GPT-6 Luna

## Conclusion
- Prompting encourages the model to behave correctly.
- Grounding provides relevant information for the model to use.
- Validation checks whether the generated response meets requirements.
- Evaluation measures how reliably the system performs across multiple examples.