# 📚 StudyBuddy AI

Your personal AI learning companion. Learn smarter, understand better, and grow every day by turning your curiosity into structured knowledge.

---

## 🌟 1. Project Introduction

**StudyBuddy AI** is an interactive, web-based educational assistant designed to help students, developers, and lifelong learners master complex academic subjects. Built using **Streamlit** and powered by Google's **Gemini AI**, it transforms any academic question into a comprehensive structured lesson, generates visual Mermaid flowcharts, filters non-educational queries, and connects learners to curated educational video resources.

---

## ✨ 2. Main Features

- **📖 Structured AI Lessons**: Generates comprehensive 9-part lessons including introductions, definitions, key concepts, types, detailed explanations, examples, real-world applications, advantages/disadvantages, and summaries.
- **🛡️ Educational Content Filter**: Automatically checks and filters out non-educational or unrelated questions to keep learning focused on academic subjects (Mathematics, Science, Computer Science, Programming, History, AI/ML, Cybersecurity, etc.).
- **📊 Visual Learning & Flowcharts**: Automatically generates Mermaid-based concept flowcharts and renders them interactively using a dark-themed visualizer.
- **🎥 YouTube Learning Resources**: Instantly provides direct links to educational video tutorials tailored to the topic being studied.
- **🚀 Popular Topics Shortcuts**: Quick-access buttons for popular subjects like Python Programming, Artificial Intelligence, Machine Learning, and Cryptography.
- **🎨 Cinematic User Interface**: Features a polished dark-mode UI with smooth gradient backgrounds, floating iconography, animated hero sections, and an automated feature slider.
- **🔄 Robust API Error Handling**: Includes automatic retries for transient service errors (e.g., 503 Service Unavailable) and clear user-friendly guidance for API quota limits.

---

## 🛠️ 3. Technologies Used

- **Python**: Core programming language.
- **Streamlit**: Interactive web application framework.
- **Google GenAI SDK (`google-genai`)**: Integration with Gemini (`gemini-3.5-flash-lite`).
- **Mermaid.js**: Client-side rendering for flowcharts and diagrams.
- **Python Dotenv (`python-dotenv`)**: Secure environment variable management.

---

## 📂 4. Project Folder Structure

```text
StudyBuddyAI/
├── .env                  # Environment variables (Gemini API key)
├── app.py                # Main Streamlit web application
├── requirements.txt      # Project dependencies configuration
├── README.md             # Project documentation
├── src/                  # Source modules package
│   ├── __init__.py
│   ├── chatbot.py        # Gemini lesson & flowchart generation logic
│   ├── config.py         # Configuration loader
│   ├── diagram_helper.py # Mermaid flowchart HTML/JS component renderer
│   ├── education_filter.py# Educational question verification filter
│   ├── practice_generator.py # Placeholder for future practice features
│   ├── prompts.py        # Placeholder for prompt templates
│   └── video_recommender.py # YouTube video link generator
├── assets/               # Static assets folder
├── data/                 # Data storage folder
└── tests/                # Test suite folder
```

---

## ⚙️ 5. Installation Instructions

1. **Clone or Download the Repository**:
   Ensure you have the project directory open on your local machine.

2. **Install Dependencies**:
   Install the required Python packages:
   ```bash
   pip install streamlit google-genai python-dotenv
   ```
   *(Or if using `requirements.txt` once populated: `pip install -r requirements.txt`)*

---

## 🔑 6. Gemini API Key Setup

1. Obtain a Gemini API key from [Google AI Studio](https://aistudio.google.com/).
2. Create or update the `.env` file in the root directory of the project:
   ```env
   GEMINI_API_KEY=your_actual_gemini_api_key_here
   ```

---

## ▶️ 7. How to Run the Streamlit Application

1. Open your terminal in the project root directory.
2. Run the Streamlit app:
   ```bash
   streamlit run app.py
   ```
3. Open the local URL provided in the terminal (typically `http://localhost:8501`) in your web browser.

---

## 📸 8. Screenshots

*(Placeholder section for application screenshots)*

- **Home & Cinematic Hero Section**:
  > *[ Insert Screenshot Here ]*

- **Generated Structured Lesson & Mermaid Flowchart**:
  > *[ Insert Screenshot Here ]*

---

## 🔮 9. Future Improvements

- **Interactive Practice Quizzes**: Implement interactive self-assessment quizzes using `src/practice_generator.py`.
- **Saved Learning History**: Add session state history to let users export or review previous lessons.
- **Advanced YouTube Integration**: Integrate the YouTube Data API to embed video players directly inside the app rather than external links.
- **Expanded Subject Categorization**: Broaden the automated educational filter with dynamic LLM-based intent classification.

---

## 📄 10. License

This project is created for educational and learning purposes. (Please refer to repository license files if applicable).
