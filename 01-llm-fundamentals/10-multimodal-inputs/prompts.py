IMAGE_DESCRIPTION_PROMPT = """
Describe the image in detail.

Identify:
1. The main object or subject.
2. Its visible physical characteristics.
3. Important components or features.
4. Any visible text.
5. The surrounding environment.

Only describe information that can reasonably be observed
in the image.

If something is unclear, acknowledge the uncertainty.
Do not invent details.
"""

VISUAL_QA_PROMPT = """
Answer the following questions based only on what is visible
in the image.

1. What is the main object in the image?
2. What colour is the laptop?
3. What can you observe about its keyboard?
4. Can you reliably read any text on the screen?
5. What is the laptop resting on?

If something cannot be determined from the image,
clearly state that you are unsure.

Do not invent details.
"""

STRUCTURED_IMAGE_PROMPT = """
Analyze the supplied image and return information about it.

Identify:
- Main object
- Object colour
- Visible components
- Surrounding environment
- Whether visible text is readable

Only include information supported by the image.
If something is unclear, acknowledge the uncertainty.
Do not invent details.
"""