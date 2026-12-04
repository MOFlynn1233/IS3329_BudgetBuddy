import os
import requests
from dotenv import load_dotenv

load_dotenv()

def ask_budget_coach(question, total_spending, forecast, budget, biggest_category):

    try:
        #Loads the API key using the environment variables
        api_key = os.getenv("OPENROUTER_API_KEY")

        response = requests.post("https://openrouter.ai/api/v1/chat/completions",
            headers={"Authorization":
                    f"Bearer {api_key}"},
            json={
                "model":"nvidia/nemotron-3-ultra-550b-a55b:free",
                "messages": [{"role": "user",
                              "content": f"""Question: {question} 
                              Current Spending: €{total_spending} 
                              Forecast Spending: €{forecast}
                             Monthly Budget: €{budget}
                            Largest Spending Category: {biggest_category}
                            You are a budgeting coach for university students. Use the information provided to answer the question.
                            Format your response as:
                            Short Answer:

                            Key Numbers:

                            Coach's Advice:

                            Action Plan:
                            - Item 1
                            - Item 2
                            - Item 3
                            Do not use HTML, do not use tables."""}]})

        data = response.json()

        #Returns the AI-generated budgeting advice
        return data["choices"][0]["message"]["content"]

    except Exception as error:
        print(error)

        return ("The AI service is currently unavailable. " "Please try again later.")