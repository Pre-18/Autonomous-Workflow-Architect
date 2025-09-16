from crewai import Agent

class DevOpsAgent(Agent):
    def __init__(self):
        super().__init__(
            name="DevOps Agent",
            role="Creates deployment plans, Dockerfiles, and CI/CD configs.",
            goal="Automate deployment and integration workflows.",
            backstory="DevOps engineer skilled in cloud deployment and CI/CD."
        )
    def deploy(self, code):
        try:
            import os
            import google.generativeai as genai
            api_key = os.getenv("GEMINI_API_KEY")
            if not api_key:
                return "Gemini API error: API key missing"
            genai.configure(api_key=api_key)
            model = genai.GenerativeModel("gemini-2.5-flash")
            prompt = f"Generate deployment plan, Dockerfile, and CI/CD config for: {code}"
            response = model.generate_content(prompt)
            return response.text if hasattr(response, 'text') else str(response)
        except Exception as e:
            return f"Gemini API error: {e}"
