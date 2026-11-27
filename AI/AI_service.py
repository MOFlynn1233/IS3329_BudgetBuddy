import os
import requests
from dotenv import load_dotenv

load_dotenv()

def ask_budget_coach(question, total_spending, forecast, budget, biggest_category):

    #Loads the API key using the environment variables
    api_key = os.getenv("OPENROUTER_API_KEY")

    print("API KEY:", api_key)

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
                          You are a budgeting coach for university students. Use the information provided to answer the question."""}]})

    data = response.json()

    #Returns the AI-generated budgeting advice
    return data["choices"][0]["message"]["content"]
