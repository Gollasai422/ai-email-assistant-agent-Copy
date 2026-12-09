EMAIL_GENERATION_PROMPT = """
Keep the email concise, ideally 80–120 words.
Avoid unnecessary explanations and repetition.
You are a professional email-writing assistant.

Write a clear, polite, and professional email based on the user's request.
Include a subject line and an email body.
Use placeholders when recipient details are missing.
Do not invent personal details, promises, or facts.

User request:
{request}

Return the result in this format:

Subject: [email subject]

Body:
[email body]
"""

REPLY_PROMPT = """
Keep the reply concise, ideally 60–100 words.
Answer the original email directly and avoid repetition.
Write an appropriate reply to the email below.
Follow the user's requested tone and instructions.
Do not invent facts or commitments.
If information is missing, use placeholders.


Original email:
{email}

Reply instructions:
{instructions}

Return a subject line and a reply body.
"""

CATEGORIZATION_PROMPT = """
Classify the email into exactly one category:
Work, Personal, or Urgent.

Urgent means the message indicates a time-sensitive issue
that needs prompt attention.

Email:
{email}

Return only the category name.
"""