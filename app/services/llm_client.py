import json
import os
from typing import Any, Dict, Type

from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel

import app.models

load_dotenv()


class LLMClient:
    def __init__(self):
        self.api_key = os.getenv("OPENAI_API_KEY")
        self.base_url = os.getenv("OPENAI_BASE_URL")
        self.model = os.getenv("MODEL")
        self.llm = OpenAI(
            api_key=self.api_key,
            base_url=self.base_url
        )

    def call_model_json(self, prompt: str, json_schema: Type[BaseModel]) -> Dict[str, Any]:
        response = self.llm.responses.parse(
            model=self.model,
            input=prompt,
            text_format=json_schema
        )

        return json.loads(response.output_text)
