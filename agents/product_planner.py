from crewai import Agent

class ProductPlannerAgent(Agent):
    def __init__(self):
        super().__init__(
            name="Product Planner",
            role="Clarifies requirements and defines user stories.",
            goal="Ensure all product requirements are clear and actionable.",
            backstory="Expert in product planning and requirement gathering."
        )
    def plan(self, product_idea):
        try:
            import os
            import google.generativeai as genai
            api_key = os.getenv("GEMINI_API_KEY")
            if not api_key:
                return "Gemini API error: API key missing"
            genai.configure(api_key=api_key)
            model = genai.GenerativeModel("gemini-2.5-flash")
            prompt = f"Clarify requirements and define user stories for: {product_idea}"
            response = model.generate_content(prompt)
            return response.text if hasattr(response, 'text') else str(response)
        except Exception as e:
            return f"Gemini API error: {e}"
