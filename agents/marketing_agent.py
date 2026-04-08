"""
Marketing Agent - Growth Marketer
Responsible for creating marketing assets, sending emails, and posting to Slack
"""

import os
import json
from tools.slack_tool import SlackPostTool
from tools.email_tool import SendEmailTool
from message_bus import send_message, create_result_message

class MarketingAgent:
    def __init__(self, llm_client, model_name):
        self.client = llm_client
        self.model = model_name
        self.slack_tool = SlackPostTool()
        self.email_tool = SendEmailTool()
    
    def call_llm(self, prompt: str) -> str:
        """Call Groq LLM"""
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "You are a Marketing expert. Return valid JSON when requested."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=4096
        )
        return response.choices[0].message.content
    
    def create_assets(self, spec: dict, pr_url: str) -> dict:
        """Create marketing assets and send to platforms"""
        print("\n[Marketing Agent] Creating launch assets...")
        
        prompt = f"""
        Create marketing assets as JSON for:
        Product Spec: {json.dumps(spec, indent=2)}
        GitHub PR URL: {pr_url}
        
        Return JSON with:
        - tagline: string (under 10 words)
        - description: string (2-3 sentences)
        - email_subject: string
        - email_body: string
        - social_posts: array of {{platform, text}}
        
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
        
        assets = json.loads(response.strip())
        
        # Send email
        test_email = os.environ.get("TEST_EMAIL", "test@example.com")
        email_status = self.email_tool._run(
            to_email=test_email,
            subject=assets.get("email_subject", "New Launch"),
            body=assets.get("email_body", "Check out our new product")
        )
        
        # Post to Slack
        slack_status = self.slack_tool._run(
            tagline=assets.get("tagline", "New Launch"),
            description=assets.get("description", "Amazing new product"),
            pr_url=pr_url
        )
        
        result = {**assets, "email_status": email_status, "slack_status": slack_status}
        send_message(create_result_message("marketing", "ceo", result))
        
        return result