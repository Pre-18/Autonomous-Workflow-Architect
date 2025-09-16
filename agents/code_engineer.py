from crewai import Agent

class CodeEngineerAgent(Agent):
    def __init__(self):
        super().__init__(
            name="Code Engineer",
            role="Generates modular code for backend, frontend, and database.",
            goal="Produce high-quality, maintainable code modules.",
            backstory="Full-stack developer with expertise in Node.js, React, and MongoDB."
        )
    def generate_code(self, design):
        try:
            import os
            import google.generativeai as genai
            api_key = os.getenv("GEMINI_API_KEY")
            if not api_key:
                return "Gemini API error: API key missing"
            genai.configure(api_key=api_key)
            model = genai.GenerativeModel("gemini-2.5-flash")
            prompt = f"Generate modular code (Node.js API, MongoDB schema, React UI) for: {design}"
            response = model.generate_content(prompt)
            return response.text if hasattr(response, 'text') else str(response)
        except Exception as e:
            return f"Gemini API error: {e}"
