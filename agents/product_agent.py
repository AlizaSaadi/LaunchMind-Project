"""
Product Agent - Product Manager
Responsible for creating product specifications
"""

import json
from message_bus import send_message, create_result_message

class ProductAgent:
    def __init__(self, llm_client, model_name):
        self.client = llm_client
        self.model = model_name
    
    def call_llm(self, prompt: str) -> str:
        """Call Groq LLM"""
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "You are a Product Manager. Return valid JSON when requested."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=4096
        )
        return response.choices[0].message.content
    
    def create_spec(self, task: str, feedback: str = None) -> dict:
        """Create product specification based on CEO's task"""
        print("\n[Product Agent] Creating product specification...")
        
        prompt = f"""
        Create a product specification as JSON based on: "{task}"
        
        {f"Previous feedback to address: {feedback}" if feedback else ""}
        
        Return JSON with:
        - value_proposition: string
        - personas: array of {{name, role, pain_point}}
        - features: array of {{name, description, priority}}
        - user_stories: array of 3 strings
        
        Return ONLY valid JSON.
        """
        
        response = self.call_llm(prompt)
        response = response.strip()
        if response.startswith('```json'):
            response = response[7:]
        if response.startswith('```'):
            response = response[3:]
        if response.endswith('```'):
            response = response[:-3]
        
        spec = json.loads(response.strip())
        
        send_message(create_result_message("product", "ceo", spec))
        return spec