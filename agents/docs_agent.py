from crewai import Agent

class DocsAgent(Agent):
    def __init__(self):
        super().__init__(
            name="Docs Agent",
            role="Writes documentation, setup guides, and API docs.",
            goal="Provide clear and comprehensive documentation for all modules.",
            backstory="Technical writer with experience in developer documentation."
        )
    def document(self, system):
        try:
            import os
            import google.generativeai as genai
            api_key = os.getenv("GEMINI_API_KEY")
            if not api_key:
                return "Gemini API error: API key missing"
            genai.configure(api_key=api_key)
            model = genai.GenerativeModel("gemini-2.5-flash")
            prompt = f"Write README, setup guide, and API docs for: {system}"
            response = model.generate_content(prompt)
            return response.text if hasattr(response, 'text') else str(response)
        except Exception as e:
            return f"Gemini API error: {e}"
