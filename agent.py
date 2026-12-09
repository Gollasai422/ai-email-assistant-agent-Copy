from langchain_ollama import ChatOllama
from prompts import (
    EMAIL_GENERATION_PROMPT,
    REPLY_PROMPT,
    CATEGORIZATION_PROMPT,
)


class EmailAssistantAgent:
    def __init__(self):
        self.llm = ChatOllama(
    model="qwen2.5:3b",
    temperature=0.3,
    num_predict=250,
    keep_alive="10m",
)

    def generate_email(self, request):
        prompt = EMAIL_GENERATION_PROMPT.format(
            request=request
        )
        return self._get_response(prompt)

    def suggest_reply(self, email, instructions=""):
        prompt = REPLY_PROMPT.format(
            email=email,
            instructions=instructions or "Use a polite, professional tone.",
        )
        return self._get_response(prompt)

    def categorize_email(self, email):
        prompt = CATEGORIZATION_PROMPT.format(
            email=email
        )
        result = self._get_response(prompt).strip().lower()

        for category in ("work", "personal", "urgent"):
            if result == category:
                return category.title()

        raise ValueError(
            f"The AI returned an unexpected category: {result}"
        )

    def _get_response(self, prompt):
        response = self.llm.invoke(prompt)
        content = response.content

        if not isinstance(content, str) or not content.strip():
            raise ValueError("The AI returned an empty response.")

        return content.strip()
