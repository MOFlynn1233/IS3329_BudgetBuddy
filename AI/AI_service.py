import os
import requests
from dotenv import load_dotenv

load_dotenv()

def ask_budget_coach(question, total_spending, forecast, budget, remaining_budget, biggest_category):

    try:
        #Loads the API key using the environment variables
        api_key = os.getenv("OPENROUTER_API_KEY")

        response = requests.post("https://openrouter.ai/api/v1/chat/completions",
            headers={"Authorization":
                    f"Bearer {api_key}"},
            json={
                "model":"nvidia/nemotron-3-ultra-550b-a55b:free",
                "messages": [{"role": "user",
                              "content": f""" You are BudgetBuddy AI, a budgeting coach for university students.
                              Question: {question}
                              Financial Information:  
                              Current Spending: €{total_spending} 
                              Forecast Spending: €{forecast}
                             Monthly Budget: €{budget}
                             Remaining Budget: €{remaining_budget}
                            Largest Spending Category: {biggest_category}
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