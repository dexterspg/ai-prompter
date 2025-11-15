from openai import OpenAI
from typing import Optional
import os


class AIService:
    """Service for AI-powered data analysis"""

    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize AI Service

        Args:
            api_key: OpenAI API key (optional, will use env var if not provided)
        """
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("OpenAI API key is required")

        self.client = OpenAI(api_key=self.api_key)

    def analyze_data(self, data_context: str, user_prompt: str, model: str = "gpt-4-turbo-preview") -> dict:
        """
        Analyze data using AI

        Args:
            data_context: String representation of the data
            user_prompt: User's question or analysis request
            model: OpenAI model to use

        Returns:
            Dictionary containing the AI response
        """
        try:
            system_message = """You are an expert data analyst. You have been provided with data from an Excel file.
            Analyze the data and provide insights based on the user's questions. Be concise, accurate, and helpful.
            If you need to perform calculations, show your work. If you identify trends or patterns, explain them clearly.
            Format your response in a clear, readable manner using markdown when appropriate."""

            messages = [
                {"role": "system", "content": system_message},
                {"role": "user", "content": f"Data:\n{data_context}\n\nQuestion: {user_prompt}"}
            ]

            response = self.client.chat.completions.create(
                model=model,
                messages=messages,
                temperature=0.7,
                max_tokens=2000
            )

            return {
                "response": response.choices[0].message.content,
                "model": model,
                "tokens_used": {
                    "prompt": response.usage.prompt_tokens,
                    "completion": response.usage.completion_tokens,
                    "total": response.usage.total_tokens
                }
            }

        except Exception as e:
            raise Exception(f"AI analysis failed: {str(e)}")

    def get_data_summary(self, data_context: str) -> dict:
        """
        Generate an automatic summary of the data

        Args:
            data_context: String representation of the data

        Returns:
            Dictionary containing the summary
        """
        prompt = """Provide a brief summary of this dataset including:
        1. What type of data it contains
        2. Key columns and their meanings
        3. Any notable patterns or observations
        4. Potential use cases or insights"""

        return self.analyze_data(data_context, prompt, model="gpt-3.5-turbo")
