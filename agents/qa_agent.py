from crewai import Agent

class QAAgent(Agent):
    def __init__(self):
        super().__init__(
            name="QA Agent",
            role="Writes and executes test cases and plans.",
            goal="Ensure code quality and reliability through testing.",
            backstory="QA specialist with experience in automated and manual testing."
        )
    def test(self, code):
        try:
            import os
            import google.generativeai as genai
            api_key = os.getenv("GEMINI_API_KEY")
            if not api_key:
                return "Gemini API error: API key missing"
            genai.configure(api_key=api_key)
            model = genai.GenerativeModel("gemini-2.5-flash")
            prompt = f"Write and execute test cases for: {code}"
            response = model.generate_content(prompt)
            return response.text if hasattr(response, 'text') else str(response)
        except Exception as e:
            return f"Gemini API error: {e}"
