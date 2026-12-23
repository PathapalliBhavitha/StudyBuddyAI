
import json
import re

from src.chatbot import client, MODEL


def get_quiz_questions(topic):
    """
    Generate 5 multiple-choice questions for a given educational topic.
    Each question contains 4 options, one correct answer, and an explanation.
    """

    prompt = f"""
    Create exactly 5 multiple-choice questions (MCQs) about: {topic}

    Requirements:
    1. Questions must be educational and suitable for students.
    2. Each question must have exactly 4 options.
    3. Only one option must be correct.
    4. Include a clear explanation of the correct answer.
    5. Use simple English.

    Return ONLY valid JSON in this format:

    [
      {{
        "question": "What is Python?",
        "options": [
          "A programming language",
          "An operating system",
          "A database",
          "A web browser"
        ],
        "correct_answer": "A programming language",
        "explanation": "Python is a popular programming language."
      }}
    ]

    Generate exactly 5 questions.
    """

    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=prompt
        )

        response_text = response.text.strip()

        # Remove Markdown code fences if Gemini adds them
        response_text = re.sub(
            r"^```(?:json)?\s*|\s*```$",
            "",
            response_text,
            flags=re.IGNORECASE
        ).strip()

        questions = json.loads(response_text)

        if not isinstance(questions, list) or len(questions) != 5:
            raise ValueError("Gemini did not return exactly 5 questions.")

        for item in questions:
            if not all(
                key in item
                for key in ["question", "options", "correct_answer", "explanation"]
            ):
                raise ValueError("A question is missing required information.")

            if not isinstance(item["options"], list) or len(item["options"]) != 4:
                raise ValueError("Each question must have exactly 4 options.")

            if item["correct_answer"] not in item["options"]:
                raise ValueError("Correct answer must match one of the options.")

        return questions

    except Exception as error:
        raise RuntimeError(
            f"Unable to generate the practice quiz: {error}"
        ) from error
