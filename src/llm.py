import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("❌ GROQ_API_KEY not found. Add it in .env file.")

llm = ChatGroq(
    temperature=0,
    groq_api_key=GROQ_API_KEY,
    model_name="llama-3.3-70b-versatile"
)

itinerary_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a helpful travel assistant. "
            "Create a day trip itinerary for {city} based on the user's interests: {interests}. "
            "Provide a brief, bulleted itinerary with approximate timings. "
            "Keep it realistic and structured."
        ),
        ("human", "Create an itinerary for my day trip."),
    ]
)
