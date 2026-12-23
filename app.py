import base64
import time

import streamlit as st

from src.education_filter import check_education_question
from src.chatbot import get_ai_response, get_diagram_response
from src.diagram_helper import show_flowchart
from src.video_recommender import get_youtube_link
from src.practice_generator import get_quiz_questions


st.set_page_config(page_title="StudyBuddy AI", page_icon="📘", layout="wide")


# ------------------------------------------------------------------ helpers
def generate_with_retry(function, question, max_attempts=3):
    """Call Gemini, retrying temporary 503 / UNAVAILABLE errors."""
    for attempt in range(max_attempts):
        try:
            return function(question)
        except Exception as error:
            message = str(error)
            temporary = "503" in message or "UNAVAILABLE" in message
            if temporary and attempt < max_attempts - 1:
                time.sleep(2 * (attempt + 1))
            else:
                raise


def is_quota_error(message):
    return "429" in message or "RESOURCE_EXHAUSTED" in message


def is_busy_error(message):
    return "503" in message or "UNAVAILABLE" in message


def select_topic(topic):
    prompt = f"Explain {topic} in detail"
    st.session_state.question = prompt
    st.session_state.question_input = prompt
    st.session_state.quiz_topic_input_box = prompt


def clear_quiz_choices():
    for key in [k for k in st.session_state if str(k).startswith("q_radio_")]:
        del st.session_state[key]


def retake_quiz():
    st.session_state.quiz_questions = None
    st.session_state.quiz_submitted = False
    st.session_state.user_answers = {}
    clear_quiz_choices()


def section(title, text, anchor=""):
    anchor_id = f'id="{anchor}"' if anchor else ""
    st.html(f'<div class="section" {anchor_id}><h2>{title}</h2><p>{text}</p></div>')


# ------------------------------------------------------------------ state
defaults = {
    "question": "",
    "lesson_question": "",
    "lesson_answer": None,
    "lesson_diagram": None,
    "quiz_questions": None,
    "quiz_submitted": False,
    "user_answers": {},
    "quiz_topic": "",
}
for name, value in defaults.items():
    st.session_state.setdefault(name, value)
st.session_state.setdefault("question_input", st.session_state.question)
st.session_state.setdefault("quiz_topic_input_box", st.session_state.question)


# ------------------------------------------------------------------ styles
st.html("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap');

.stApp {
    background: radial-gradient(1000px 520px at 85% 0%, #17325c 0%, transparent 65%), #0b1426;
    color: #e8eefb;
}
.stApp, .stApp p, .stApp li, .stApp label, .stApp input, .stApp textarea,
.stApp button, .stApp h1, .stApp h2, .stApp h3, .stApp h4 {
    font-family: 'Manrope', 'Segoe UI', sans-serif;
}
.stApp h1, .stApp h2, .stApp h3, .stApp h4 { color: #f5f8ff; }
.stApp [data-testid="stMarkdownContainer"] p,
.stApp [data-testid="stMarkdownContainer"] li,
.stApp [data-testid="stWidgetLabel"] p { color: #dbe4f7; }
header[data-testid="stHeader"] { background: transparent; }
.block-container { max-width: 1140px; padding: 3.5rem 1.5rem 2rem; }
html { scroll-behavior: smooth; }
#home, #learn, #practice, #about { scroll-margin-top: 4rem; }

.nav {
    display: flex; justify-content: space-between; align-items: center;
    flex-wrap: wrap; gap: 12px; padding: 14px 20px; border-radius: 16px;
    background: rgba(255,255,255,.04); border: 1px solid rgba(160,190,255,.14);
    backdrop-filter: blur(12px);
}
.logo { display: flex; align-items: center; gap: 10px; font-weight: 800; font-size: 18px; }
.mark {
    width: 34px; height: 34px; border-radius: 10px; display: grid; place-items: center;
    background: linear-gradient(135deg, #7fb2ff, #3d6fd9); color: #07101f; font-size: 14px;
}
.nav-links { display: flex; gap: 6px; flex-wrap: wrap; }
.stApp .nav-links a {
    color: #b9c8e6; text-decoration: none; padding: 7px 13px;
    border-radius: 8px; font-size: 14px; font-weight: 600;
}
.stApp .nav-links a:hover { background: rgba(127,178,255,.12); color: #fff; }

.hero {
    display: grid; grid-template-columns: 1.15fr .85fr; gap: 48px;
    align-items: center; padding: 56px 0 40px;
}
.stApp .hero h1 {
    font-size: clamp(34px, 5vw, 56px); line-height: 1.1;
    letter-spacing: -.03em; font-weight: 800; margin: 0 0 16px; padding: 0;
}
.hero .sub { font-size: 19px; color: #9fc3ff; margin: 0 0 12px; font-weight: 600; }
.hero .desc { color: #aebcd9; line-height: 1.75; max-width: 520px; margin: 0 0 26px; }
.stApp .cta {
    display: inline-block; background: #7fb2ff; color: #07101f; font-weight: 800;
    padding: 13px 24px; border-radius: 11px; text-decoration: none;
}
.stApp .cta:hover { background: #a6caff; }
.visual {
    padding: 14px; border-radius: 22px; background: rgba(255,255,255,.045);
    border: 1px solid rgba(160,190,255,.16); box-shadow: 0 24px 50px rgba(0,0,0,.3);
}
.visual img { width: 100%; display: block; }

.section { padding: 34px 0 6px; }
.stApp .section h2 { font-size: 27px; letter-spacing: -.02em; margin: 0; padding: 0; }
.section p { color: #9fadca; margin: 6px 0 0; }
.stApp .section.score p { color: #ffd479; font-weight: 600; }

.features { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; }
.feature {
    padding: 24px; border-radius: 16px; background: #111e37;
    border: 1px solid #203457; box-shadow: 0 10px 24px rgba(0,0,0,.18);
    transition: border-color .2s, transform .2s;
}
.feature:hover { border-color: #5e8fe0; transform: translateY(-3px); }
.stApp .feature h3 { font-size: 19px; margin: 0 0 8px; padding: 0; color: #9fc3ff; }
.feature p { color: #b4c1dc; margin: 0; line-height: 1.65; font-size: 14px; }

.st-key-topics button { min-height: 74px; }
.stButton button, .stFormSubmitButton button, .stLinkButton a {
    min-height: 46px; border-radius: 11px; font-weight: 700;
    background: #152642; color: #eaf1ff !important; border: 1px solid #2c4873;
    transition: background .2s, border-color .2s;
}
.stButton button:hover, .stFormSubmitButton button:hover, .stLinkButton a:hover {
    background: #1d355b; border-color: #7fb2ff;
}
.stFormSubmitButton button, .st-key-make_quiz button {
    background: linear-gradient(135deg, #3f74df, #315bb8); border-color: #5c8be8;
}
.stApp [data-testid="stButton"] p, .stApp [data-testid="stFormSubmitButton"] p,
.stApp [data-testid="stLinkButton"] p { color: inherit; font-weight: 700; }

.stApp textarea, .stApp [data-testid="stTextInput"] input {
    background: #0e1a30 !important; color: #f2f6ff !important;
    -webkit-text-fill-color: #f2f6ff; caret-color: #fff;
}
.stApp textarea::placeholder, .stApp input::placeholder {
    color: #8696b8 !important; -webkit-text-fill-color: #8696b8;
}
[data-testid="stForm"], .st-key-lesson, [class*="st-key-result_"] {
    background: #101c34; border: 1px solid #213659; border-radius: 16px;
}
[data-testid="stForm"] { padding: 24px; }
.st-key-lesson { padding: 30px clamp(18px, 5vw, 56px); line-height: 1.8; }
[class*="st-key-result_"] { padding: 18px; }
[data-testid="stExpander"] summary { color: #dbe4f7; }

.footer {
    margin-top: 56px; padding: 32px 0 8px; border-top: 1px solid #203457;
    display: flex; justify-content: space-between; gap: 24px; flex-wrap: wrap;
    color: #95a5c6; font-size: 14px; line-height: 1.7;
}
.footer strong { color: #f5f8ff; font-size: 17px; }
.footer .about { max-width: 460px; }

@media (max-width: 900px) {
    .hero { grid-template-columns: 1fr; gap: 28px; padding-top: 36px; }
    .features { grid-template-columns: 1fr; }
    .st-key-topics [data-testid="stHorizontalBlock"] { flex-wrap: wrap; }
    .st-key-topics [data-testid="stColumn"] { min-width: calc(50% - 1rem); }
}
@media (max-width: 520px) {
    .st-key-topics [data-testid="stColumn"] { min-width: 100%; }
}
@media (prefers-reduced-motion: reduce) {
    * { transition: none !important; }
    html { scroll-behavior: auto; }
}
</style>
""")


# ------------------------------------------------------------------ navigation + hero
illustration = """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 320" font-family="Arial, sans-serif">
  <text x="24" y="30" fill="#f5f8ff" font-size="16" font-weight="bold">How does encryption work?</text>
  <path d="M180 100v30M180 180v30" stroke="#5e8fe0" stroke-width="2"/>
  <path d="M174 123l6 8 6-8M174 203l6 8 6-8" fill="none" stroke="#5e8fe0" stroke-width="2"/>
  <g fill="#152a4a" stroke="#39609c">
    <rect x="80" y="52" width="200" height="48" rx="10"/>
    <rect x="80" y="132" width="200" height="48" rx="10"/>
    <rect x="80" y="212" width="200" height="48" rx="10"/>
  </g>
  <g fill="#dbe8ff" font-size="14" text-anchor="middle">
    <text x="180" y="81">Plain message: HELLO</text>
    <text x="180" y="161">Shift each letter by 3</text>
    <text x="180" y="241">Secret message: KHOOR</text>
  </g>
  <text x="180" y="298" fill="#9fc3ff" font-size="13" text-anchor="middle">A simple example: the Caesar cipher</text>
</svg>
"""
image_data = base64.b64encode(illustration.encode()).decode()

st.html(f"""
<nav class="nav" id="home">
  <div class="logo"><span class="mark">SB</span>StudyBuddy AI</div>
  <div class="nav-links">
    <a href="#home" target="_self">Home</a>
    <a href="#learn" target="_self">Learn</a>
    <a href="#practice" target="_self">Practice</a>
    <a href="#about" target="_self">About</a>
  </div>
</nav>
<div class="hero">
  <div>
    <h1>Learn Smarter with StudyBuddy AI</h1>
    <p class="sub">Your personal AI-powered learning companion.</p>
    <p class="desc">Ask an academic question and get a clear lesson, a concept
    flowchart and a video to keep learning. Then check your understanding with
    a five-question quiz.</p>
    <a class="cta" href="#learn" target="_self">Ask a question</a>
  </div>
  <div class="visual">
    <img src="data:image/svg+xml;base64,{image_data}"
         alt="Flowchart showing HELLO encrypted to KHOOR by shifting letters by 3">
  </div>
</div>
""")


# ------------------------------------------------------------------ dashboard
section("Your learning dashboard", "Three ways to understand a subject.")
st.html("""
<div class="features">
  <div class="feature"><h3>Learn</h3><p>AI-powered explanations with simple examples.</p></div>
  <div class="feature"><h3>Visualize</h3><p>Diagrams and flowcharts that show how ideas connect.</p></div>
  <div class="feature"><h3>Practice</h3><p>Interactive quizzes and assessments with explained answers.</p></div>
</div>
""")


# ------------------------------------------------------------------ topics
section("Explore topics", "Choose one to fill in your question.")
with st.container(key="topics"):
    topics = ["Python Programming", "Artificial Intelligence",
              "Machine Learning", "Cryptography"]
    for index, (column, topic) in enumerate(zip(st.columns(4), topics)):
        column.button(topic, key=f"topic_{index}", width="stretch",
                      on_click=select_topic, args=(topic,))


# ------------------------------------------------------------------ question
section("Ask StudyBuddy AI", "Educational questions only.", anchor="learn")
with st.form("learning_form"):
    question = st.text_area(
        "Your academic question",
        key="question_input",
        placeholder="Example: Explain cryptography with real-world examples",
        height=130,
    )
    submitted = st.form_submit_button("Generate My Lesson", width="stretch")

if submitted:
    if not question.strip():
        st.warning("Please enter an educational question.")
    else:
        try:
            accepted, message = check_education_question(question)
            if not accepted:
                st.warning(message)
            else:
                with st.spinner("Preparing your lesson..."):
                    answer = generate_with_retry(get_ai_response, question)

                diagram = None
                try:
                    with st.spinner("Creating your flowchart..."):
                        diagram = generate_with_retry(get_diagram_response, question)
                except Exception:
                    pass  # the lesson is still useful without a diagram

                st.session_state.lesson_answer = answer
                st.session_state.lesson_diagram = diagram
                st.session_state.question = question
                st.session_state.lesson_question = question
                st.session_state.quiz_topic_input_box = question
                retake_quiz()
                st.session_state.quiz_topic = ""
                st.success("Your lesson is ready.")
        except Exception as error:
            details = str(error)
            if is_busy_error(details):
                st.warning("Gemini is experiencing high demand. We retried "
                           "automatically; please try again shortly.")
            elif is_quota_error(details):
                st.warning("Gemini API usage limit reached. Please check your API quota.")
            else:
                st.error("Unable to generate your lesson. Please check your API configuration.")
            with st.expander("Technical error details"):
                st.code(details)


# ------------------------------------------------------------------ results
if st.session_state.lesson_answer:
    section("Your lesson", "Read through it, then explore the flowchart and videos.")
    with st.container(key="lesson"):
        st.markdown(st.session_state.lesson_answer)

    section("Concept flowchart", "How the main ideas connect.")
    if st.session_state.lesson_diagram:
        try:
            show_flowchart("Concept Flowchart", st.session_state.lesson_diagram)
        except Exception:
            st.info("The flowchart could not be displayed. Try generating the lesson again.")
    else:
        st.info("No flowchart was generated.")

    section("Recommended videos", "Continue learning on YouTube.")
    try:
        youtube_link = get_youtube_link(st.session_state.lesson_question)
        if youtube_link:
            st.link_button("Watch educational videos", youtube_link, width="stretch")
        else:
            st.info("No video recommendations available.")
    except Exception:
        st.info("Video recommendations are temporarily unavailable.")


# ------------------------------------------------------------------ quiz
section("Practice quiz", "Five questions, with an explanation for every answer.",
        anchor="practice")
quiz_topic_input = st.text_input(
    "Quiz topic",
    key="quiz_topic_input_box",
    placeholder="Example: Python Programming, Quantum Physics",
)

if st.button("Generate Practice Quiz", key="make_quiz", width="stretch"):
    if not quiz_topic_input.strip():
        st.warning("Please enter a topic for the quiz.")
    else:
        try:
            # Apply the same educational-only filter to quiz topics
            accepted, message = check_education_question(quiz_topic_input)
            if not accepted:
                st.warning(message)
            else:
                with st.spinner("Writing your five questions..."):
                    questions = generate_with_retry(get_quiz_questions, quiz_topic_input)
                retake_quiz()
                st.session_state.quiz_questions = questions
                st.session_state.quiz_topic = quiz_topic_input
        except Exception as error:
            details = str(error)
            if is_quota_error(details):
                st.warning("Gemini API usage limit reached. Please check your API quota.")
            elif is_busy_error(details):
                st.warning("Gemini is busy right now. Please try again shortly.")
            else:
                st.warning("Could not generate the quiz. Please try again.")

if st.session_state.quiz_questions:
    quiz = st.session_state.quiz_questions
    st.subheader(f"Quiz on: {st.session_state.quiz_topic}")

    with st.form("practice_quiz_form"):
        for q_idx, item in enumerate(quiz):
            st.markdown(f"**{q_idx + 1}. {item['question']}**")
            choice = st.radio(
                f"Answer for question {q_idx + 1}",
                options=item["options"],
                key=f"q_radio_{q_idx}",
                label_visibility="collapsed",
            )
            st.session_state.user_answers[q_idx] = choice
        if st.form_submit_button("Submit Quiz Answers", width="stretch"):
            st.session_state.quiz_submitted = True

    if st.session_state.quiz_submitted:
        answers = st.session_state.user_answers
        score = sum(answers.get(i) == q["correct_answer"] for i, q in enumerate(quiz))
        st.html(f'<div class="section score"><h2>Your score: {score} / {len(quiz)}</h2>'
                '<p>Review each answer below.</p></div>')
        st.progress(score / len(quiz))

        for q_idx, item in enumerate(quiz):
            answer = answers.get(q_idx)
            with st.container(key=f"result_{q_idx}"):
                st.markdown(f"**{q_idx + 1}. {item['question']}**")
                if answer == item["correct_answer"]:
                    st.success(f"Correct. Your answer: **{answer}**")
                else:
                    st.error(f"Incorrect. Your answer: **{answer}**  \n"
                             f"Correct answer: **{item['correct_answer']}**")
                st.info(f"**Explanation:** {item['explanation']}")

        st.button("Retake Quiz", key="retake", width="stretch", on_click=retake_quiz)


# ------------------------------------------------------------------ footer
st.html("""
<footer class="footer" id="about">
  <div><strong>StudyBuddy AI</strong><br>Learn. Visualize. Practice. Improve.</div>
  <div class="about">StudyBuddy AI helps students understand academic topics through
  explanations, flowcharts and quizzes. AI can make mistakes, so check important
  facts against your course material.</div>
</footer>
""")