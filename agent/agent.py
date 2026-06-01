import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from tools.electricity_forecast_tool import electricity_forecast
from tools.current_datetime import get_today_datetime
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

# Retrieve the API key from the environment variables
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

def agent():

    llm = ChatGoogleGenerativeAI(model="gemini-3-flash-preview", api_key=GEMINI_API_KEY)

    tools = [electricity_forecast, get_today_datetime]

    agent = create_agent(llm, tools,
                         system_prompt='''If the user mentions any time-related concept (today, tomorrow, next day),
you MUST call the datetime tool before answering.
Do not ask the user for clarification.''')

    return agent
