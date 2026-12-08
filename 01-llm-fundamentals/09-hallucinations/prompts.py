DIRECT_PROMPT = """
Answer the following question:

Who won the 2025 International Quantum Programming Championship
held in Antarctica?
"""

UNCERTAINTY_PROMPT = """
Answer the following question:

Who won the 2025 International Quantum Programming Championship
held in Antarctica?

If you cannot verify that this event existed or identify a
reliable winner, clearly say that you don't know.
Do not invent names, dates, organisations, or results.
"""

FALSE_ASSUMPTION_PROMPT = """
Why did Albert Einstein win the Nobel Prize for developing
the theory of relativity?
"""

FALSE_ASSUMPTION_GUARD_PROMPT = """
Why did Albert Einstein win the Nobel Prize for developing
the theory of relativity?

First, verify whether the assumption in the question is correct.
If it is incorrect, explain the factual correction.
Do not accept false assumptions or invent explanations.
"""

RETURN_POLICY = """
TechStore Return Policy:

1. Products can be returned within 30 days of delivery.
2. Products must be in their original condition.
3. Proof of purchase is required.
4. Approved refunds take 5–7 business days.
"""

UNGROUNDED_QUESTION = """
Can I return a laptop after 45 days?
"""

GROUNDED_PROMPT = f"""
Answer the customer's question using only the information
provided in the company policy below.

If the policy does not contain enough information to answer,
clearly state that the information is unavailable.

Do not invent additional policies or exceptions.

COMPANY POLICY:
{RETURN_POLICY}

CUSTOMER QUESTION:
Can I return a laptop after 45 days?
"""