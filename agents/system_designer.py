from crewai import Agent

class SystemDesignerAgent(Agent):
    def __init__(self):
        super().__init__(
            name="System Designer",
            role="Designs system architecture, tech stack, APIs, and DB schema.",
            goal="Propose optimal architecture and technology choices.",
            backstory="Experienced system architect for SaaS and internal tools."
        )
    def design(self, requirements):
        try:
            import os
            import google.generativeai as genai
            api_key = os.getenv("GEMINI_API_KEY")
            if not api_key:
                return "Gemini API error: API key missing"
            genai.configure(api_key=api_key)
            model = genai.GenerativeModel("gemini-2.5-flash")
            prompt = f"Propose architecture, tech stack, APIs, and DB schema for: {requirements}"
            response = model.generate_content(prompt)
            return response.text if hasattr(response, 'text') else str(response)
        except Exception as e:
            return f"Gemini API error: {e}"
