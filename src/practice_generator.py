
import json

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

        if not response.text:
            raise ValueError("Gemini returned an empty response.")

        response_text = response.text.strip()

        # Remove Markdown code fences if Gemini adds them.
        if response_text.startswith("```"):
            response_text = response_text[3:]

            if response_text[:4].lower() == "json":
                response_text = response_text[4:]

            response_text = response_text.lstrip()

        if response_text.endswith("```"):
            response_text = response_text[:-3].rstrip()

        questions = json.loads(response_text)

        if not isinstance(questions, list) or len(questions) != 5:
            raise ValueError(
                "Gemini did not return exactly 5 questions."
            )

        required_keys = [
            "question",
            "options",
            "correct_answer",
            "explanation"
        ]

        for item in questions:

            if not isinstance(item, dict):
                raise ValueError("Invalid question format.")

            if not all(key in item for key in required_keys):
                raise ValueError(
                    "A question is missing required information."
                )

            if not isinstance(item["question"], str) or not item["question"].strip():
                raise ValueError("Question text cannot be empty.")

            if not isinstance(item["options"], list) or len(item["options"]) != 4:
                raise ValueError(
                    "Each question must have exactly 4 options."
                )

            if not all(
                isinstance(option, str) and option.strip()
                for option in item["options"]
            ):
                raise ValueError("All options must contain valid text.")

            if not isinstance(item["correct_answer"], str):
                raise ValueError("Correct answer must be text.")

            if item["correct_answer"] not in item["options"]:
                raise ValueError(
                    "Correct answer must match one of the options."
                )

            if not isinstance(item["explanation"], str) or not item["explanation"].strip():
                raise ValueError("Explanation cannot be empty.")

        return questions

    except Exception as error:
        raise RuntimeError(
            f"Unable to generate the practice quiz: {error}"
        ) from error
