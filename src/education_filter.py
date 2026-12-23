
def check_education_question(question):

    if not question or not question.strip():
        return False, "Please enter an educational question."

    question = question.lower().strip()

    educational_topics = [
        "math", "mathematics", "algebra", "geometry",
        "physics", "chemistry", "biology", "science",
        "history", "geography", "english", "grammar",
        "python", "java", "c programming", "programming",
        "computer science", "artificial intelligence",
        "machine learning", "data science",
        "cryptography", "cybersecurity", "network security",
        "database", "sql", "operating system",
        "cloud computing", "engineering", "technology",
        "algorithm", "data structure", "web development",
        "html", "css", "javascript", "computer networks",
        "mathematical", "education", "learning"
    ]

    if any(topic in question for topic in educational_topics):
        return True, "Educational question accepted!"

    return False, (
        "Sorry! StudyBuddy AI answers only educational "
        "and academic questions. Please ask about a subject "
        "or learning topic."
    )
