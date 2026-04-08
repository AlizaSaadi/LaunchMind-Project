"""
Engineer Agent - Builder
Responsible for creating HTML and GitHub PRs
"""

import json
from tools.github_tool import GitHubPRTool
from message_bus import send_message, create_result_message

class EngineerAgent:
    def __init__(self, llm_client, model_name):
        self.client = llm_client
        self.model = model_name
        self.github_tool = GitHubPRTool()
    
    def call_llm(self, prompt: str) -> str:
        """Call Groq LLM"""
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "You are an Engineer. Return HTML code when requested."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=4096
        )
        return response.choices[0].message.content
    
    def build_landing_page(self, spec: dict, feedback: str = None) -> dict:
        """Build HTML landing page and create GitHub PR"""
        print("\n[Engineer Agent] Building landing page...")
        
        prompt = f"""
        Create a complete HTML/CSS landing page based on this spec:
        {json.dumps(spec, indent=2)}
        
        {f"Revision feedback: {feedback}" if feedback else ""}
        
        Requirements:
        - Headline matches value_proposition
        - List all 5 features
        - Include CTA button
        - Responsive CSS
        - Professional design
        
        Return ONLY the HTML code.
        """
        
        html = self.call_llm(prompt)
        
        html = html.strip()
        if html.startswith('```html'):
            html = html[7:]
        if html.startswith('```'):
            html = html[3:]
        if html.endswith('```'):
            html = html[:-3]
        
        pr_url = self.github_tool._run(html.strip(), spec)
        
        result = {"pr_url": pr_url}
        send_message(create_result_message("engineer", "ceo", result))
        
        return result