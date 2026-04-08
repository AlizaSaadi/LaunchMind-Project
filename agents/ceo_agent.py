"""
CEO Agent - Orchestrator
Responsible for decomposing ideas, delegating tasks, and reviewing outputs
"""

import json
from message_bus import send_message, create_task_message, create_revision_request_message

class CEOAgent:
    def __init__(self, llm_client, model_name):
        self.client = llm_client
        self.model = model_name
        self.max_attempts = 3
    
    def call_llm(self, prompt: str) -> str:
        """Call Groq LLM"""
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "You are a CEO. Return valid JSON when requested."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=4096
        )
        return response.choices[0].message.content
    
    def decompose_idea(self, idea: str) -> dict:
        """Decompose startup idea into tasks for other agents"""
        print("\n[CEO] Decomposing startup idea...")
        
        prompt = f"""
        Decompose this startup idea into 3 specific tasks as JSON:
        Idea: "{idea}"
        
        Return ONLY valid JSON with keys:
        - product_task: what Product Agent should deliver
        - engineer_task: what Engineer Agent should build
        - marketing_task: what Marketing Agent should create
        """
        
        response = self.call_llm(prompt)
        response = response.strip()
        if response.startswith('```json'):
            response = response[7:]
        if response.startswith('```'):
            response = response[3:]
        if response.endswith('```'):
            response = response[:-3]
        
        tasks = json.loads(response.strip())
        
        send_message(create_task_message("ceo", "system", "Decompose idea", {"idea": idea, "tasks": tasks}))
        
        return tasks
    
    def review_product_spec(self, spec: dict) -> dict:
        """Review product agent output and request revisions if needed"""
        print("\n[CEO] Reviewing product specification...")
        
        prompt = f"""
        Review this product spec and decide if it's ready:
        {json.dumps(spec, indent=2)}
        
        Return JSON: {{"acceptable": true/false, "feedback": "specific issues if any", "issues": []}}
        Be strict. Only accept if truly ready.
        """
        
        response = self.call_llm(prompt)
        response = response.strip()
        if response.startswith('```json'):
            response = response[7:]
        if response.startswith('```'):
            response = response[3:]
        if response.endswith('```'):
            response = response[:-3]
        
        review = json.loads(response.strip())
        
        if not review.get("acceptable", True):
            send_message(create_revision_request_message("ceo", "product", review.get("feedback", ""), review.get("issues", [])))
            print(f"   Review: NOT ACCEPTED - {review.get('feedback', '')}")
        else:
            print(f"   Review: ACCEPTED")
        
        return review
    
    def review_engineer_output(self, pr_url: str, spec: dict) -> dict:
        """Review engineer output (optional - for bonus)"""
        print("\n[CEO] Reviewing engineer output...")
        # Simple acceptance for now
        return {"acceptable": True, "feedback": ""}