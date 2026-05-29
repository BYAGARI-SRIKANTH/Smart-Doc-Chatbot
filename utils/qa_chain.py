import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

# Configure Gemini API key from .env file
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))


def get_answer(question: str, context_chunks: list[str]) -> str:
    """
    Send the retrieved chunks + user question to Gemini
    and return the AI-generated answer.
    """
    context = "\n\n---\n\n".join(context_chunks)

    prompt = f"""You are a helpful document Q&A assistant.
Answer the question ONLY based on the document context provided below.
If the answer is not in the context, say: "I couldn't find that in the document."

DOCUMENT CONTEXT:
{context}

QUESTION:
{question}

ANSWER:"""

    try:
        model = genai.GenerativeModel("gemini-2.5-flash")
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error generating answer: {str(e)}"
