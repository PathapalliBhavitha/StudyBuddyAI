
from google import genai
from src.config import GEMINI_API_KEY

if not GEMINI_API_KEY:
    raise ValueError("Gemini API key not found. Check your .env file.")

client = genai.Client(api_key=GEMINI_API_KEY)

MODEL = "gemini-3.5-flash-lite"


# --------------------------------
# GENERATE EDUCATIONAL LESSON
# --------------------------------

def get_ai_response(question):

    prompt = f"""
    You are StudyBuddy AI, an educational-only assistant.

    STRICT RULES:
    1. Answer ONLY educational and academic questions.
    2. Support Mathematics, Science, Physics, Chemistry,
       Biology, History, Geography, Computer Science,
       Programming, AI, ML, Engineering, Technology,
       Cybersecurity and Cryptography.
    3. Reject unrelated questions politely.
    4. Do not answer entertainment, personal, social,
       or general non-educational requests.

    FOR EDUCATIONAL QUESTIONS, INCLUDE:

    1. Introduction
    2. Definition
    3. Important concepts
    4. Types
    5. Detailed explanation
    6. Examples
    7. Real-world applications
    8. Advantages and disadvantages
    9. Summary

    Explain everything in simple English.
    Use clear headings, bullet points and examples.
    Include relevant diagrams or flowchart descriptions
    in the explanation when useful.

    Student question: {question}
    """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text


# --------------------------------
# GENERATE TOPIC-SPECIFIC FLOWCHART
# --------------------------------

def get_diagram_response(question):

    prompt = f"""
    Create a meaningful educational flowchart for:

    Topic: {question}

    REQUIREMENTS:
    1. Use Mermaid flowchart syntax.
    2. Start with flowchart TD.
    3. Use short and simple labels.
    4. Show the important concepts and their relationships.
    5. Make the flowchart specific to the given topic.
    6. Use valid Mermaid node IDs.
    7. Return ONLY Mermaid code.
    8. Do not include Markdown code fences.
    9. Do not include explanations outside the diagram.

    Generate a clear and accurate flowchart.
    """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    diagram = response.text.strip()

    # Remove Markdown code fences if Gemini adds them
    diagram = diagram.replace("```mermaid", "")
    diagram = diagram.replace("```", "")

    return diagram.strip()
