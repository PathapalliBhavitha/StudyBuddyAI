
import streamlit as st
import streamlit.components.v1 as components
import time

from src.education_filter import check_education_question
from src.chatbot import get_ai_response, get_diagram_response
from src.diagram_helper import show_flowchart
from src.video_recommender import get_youtube_link
from src.practice_generator import get_quiz_questions


# ==========================================
# PAGE SETTINGS
# ==========================================

st.set_page_config(
    page_title="StudyBuddy AI",
    page_icon="📚",
    layout="wide"
)


# ==========================================
# GEMINI RETRY FUNCTION
# ==========================================

def generate_with_retry(function, question, max_attempts=3):

    for attempt in range(max_attempts):

        try:
            return function(question)

        except Exception as error:

            error_message = str(error)

            temporary_error = (
                "503" in error_message
                or "UNAVAILABLE" in error_message
            )

            if temporary_error and attempt < max_attempts - 1:

                wait_time = 2 * (attempt + 1)

                time.sleep(wait_time)

            else:
                raise


# ==========================================
# CINEMATIC WEBSITE DESIGN
# ==========================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        -45deg,
        #080d1d,
        #17132e,
        #171d38,
        #101827
    );

    background-size: 400% 400%;
    animation: backgroundMove 18s ease infinite;
    color: white;
}

@keyframes backgroundMove {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3 {
    color: white !important;
}


/* Glowing background */

.stApp::before,
.stApp::after {
    content: "";
    position: fixed;
    width: 220px;
    height: 220px;
    border-radius: 50%;
    filter: blur(65px);
    pointer-events: none;
    z-index: 0;
    animation: glowMove 10s ease-in-out infinite alternate;
}

.stApp::before {
    top: 10%;
    left: 2%;
    background: rgba(139, 92, 246, 0.15);
}

.stApp::after {
    bottom: 5%;
    right: 2%;
    background: rgba(59, 130, 246, 0.15);
}

@keyframes glowMove {
    from {
        transform: translate(0, 0);
    }

    to {
        transform: translate(40px, -35px);
    }
}


/* Hero section */

.hero-section {
    text-align: center;
    padding: 20px 10px 30px;
    animation: fadeUp 1.2s ease;
}

.hero-book {
    font-size: 78px;
    display: inline-block;
    animation: bookFloat 3s ease-in-out infinite;
    filter: drop-shadow(
        0 0 20px rgba(167, 139, 250, 0.6)
    );
}

@keyframes bookFloat {
    0%, 100% {
        transform: translateY(0) rotate(-5deg);
    }

    50% {
        transform: translateY(-18px) rotate(5deg);
    }
}

.hero-title {
    font-size: clamp(38px, 6vw, 64px);
    font-weight: 900;
    color: white;
    letter-spacing: -2px;
    margin-top: 8px;
}

.hero-title span {
    background: linear-gradient(
        90deg,
        #c4b5fd,
        #818cf8
    );

    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-tag {
    color: #c4b5fd;
    letter-spacing: 3px;
    font-size: 12px;
    margin-top: 12px;
}

.hero-subtitle {
    color: #c2c9df;
    font-size: 16px;
    margin-top: 14px;
    line-height: 1.8;
}

@keyframes fadeUp {
    from {
        opacity: 0;
        transform: translateY(30px);
    }

    to {
        opacity: 1;
        transform: translateY(0);
    }
}


/* Floating icons */

.floating-icons {
    display: flex;
    justify-content: center;
    gap: 35px;
    padding: 12px;
    font-size: 27px;
}

.float-item {
    display: inline-block;
    animation: iconFloat 2.5s ease-in-out infinite;
}

.float-item:nth-child(2) {
    animation-delay: .4s;
}

.float-item:nth-child(3) {
    animation-delay: .8s;
}

.float-item:nth-child(4) {
    animation-delay: 1.2s;
}

@keyframes iconFloat {
    0%, 100% {
        transform: translateY(0);
    }

    50% {
        transform: translateY(-13px);
    }
}


/* Section headings */

.section-heading {
    font-size: 25px;
    font-weight: 800;
    color: white;
    margin: 15px 0;
}


/* Feature cards */

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: linear-gradient(
        145deg,
        rgba(35, 43, 73, .94),
        rgba(26, 27, 54, .94)
    );

    border: 1px solid rgba(167, 139, 250, .2);
    border-radius: 18px;
    transition: all .35s ease;
}

div[data-testid="stVerticalBlockBorderWrapper"]:hover {
    transform: translateY(-7px);
    border-color: #a78bfa;

    box-shadow:
        0 15px 35px rgba(124, 58, 237, .25);
}


/* Question input */

div[data-testid="stRadio"] label,
div[data-testid="stRadio"] label p,
div[data-testid="stRadio"] div[data-testid="stMarkdownContainer"] p {
    color: #FFFFFF !important;
}

div[data-testid="stTextArea"] textarea {
    background: #171e36;
    color: white;
    border: 1px solid #514477;
    border-radius: 14px;
}

div[data-testid="stTextArea"] textarea:focus {
    border-color: #a78bfa;
    box-shadow: 0 0 15px rgba(167, 139, 250, .25);
}

div[data-testid="stTextArea"] textarea::placeholder {
    color: #a5acc5;
}


/* Buttons */

div.stButton > button,
div.stFormSubmitButton > button,
div.stLinkButton > a {

    background: linear-gradient(
        90deg,
        #7c3aed,
        #6366f1
    );

    color: white !important;
    border: none;
    border-radius: 12px;
    font-weight: 700;
    min-height: 45px;
    transition: all .3s ease;
}

div.stButton > button:hover,
div.stFormSubmitButton > button:hover,
div.stLinkButton > a:hover {

    transform: translateY(-3px);

    box-shadow:
        0 8px 25px rgba(124, 58, 237, .4);
}


/* Footer */

.footer {
    text-align: center;
    color: #929bb8;
    padding: 30px 10px;
    line-height: 2;
    font-size: 13px;
}


/* Accessibility */

@media (prefers-reduced-motion: reduce) {

    *,
    *::before,
    *::after {
        animation: none !important;
        transition: none !important;
    }
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# HERO SECTION
# ==========================================

st.html("""
<div class="hero-section">

    <div class="hero-book">📚</div>

    <div class="floating-icons">
        <span class="float-item">💡</span>
        <span class="float-item">🎓</span>
        <span class="float-item">🧠</span>
        <span class="float-item">💻</span>
    </div>

    <div class="hero-title">
        StudyBuddy <span>AI</span>
    </div>

    <div class="hero-tag">
        ✦ YOUR PERSONAL AI LEARNING COMPANION
    </div>

    <div class="hero-subtitle">
        Learn smarter. Understand better. Grow every day.
        <br>
        Turn your curiosity into knowledge.
    </div>

</div>
""")


# ==========================================
# AUTOMATIC CINEMATIC SLIDER
# ==========================================

slider_html = """
<!DOCTYPE html>
<html>
<head>

<style>

* {
    box-sizing: border-box;
}

body {
    margin: 0;
    background: transparent;
    font-family: Arial, sans-serif;
    overflow: hidden;
}

.slider {
    width: 100%;
    height: 190px;
    overflow: hidden;
    border-radius: 22px;
    border: 1px solid rgba(167,139,250,.35);
    background: #171d38;
}

.slides {
    display: flex;
    width: 300%;
    height: 100%;
    animation: slideShow 15s infinite;
}

.slide {
    width: 33.333%;
    height: 100%;
    display: flex;
    align-items: center;
    justify-content: space-around;
    padding: 20px 8%;
    background: linear-gradient(120deg, #25204c, #172b50);
}

.slide:nth-child(2) {
    background: linear-gradient(120deg, #29204e, #173a4e);
}

.slide:nth-child(3) {
    background: linear-gradient(120deg, #1b2850, #36204d);
}

.slide-content {
    color: white;
}

.slide-content h2 {
    font-size: 26px;
    margin: 0 0 12px;
}

.slide-content p {
    color: #d0d4ed;
    font-size: 14px;
    line-height: 1.6;
}

.slide-icon {
    font-size: 65px;
    animation: iconPulse 2s ease-in-out infinite;
}

@keyframes iconPulse {
    0%, 100% {
        transform: scale(1);
    }

    50% {
        transform: scale(1.12);
    }
}

@keyframes slideShow {
    0%, 27% {
        transform: translateX(0);
    }

    33%, 60% {
        transform: translateX(-33.333%);
    }

    66%, 93% {
        transform: translateX(-66.666%);
    }

    100% {
        transform: translateX(0);
    }
}

@media (max-width: 600px) {

    .slider {
        height: 165px;
    }

    .slide {
        padding: 12px;
    }

    .slide-content h2 {
        font-size: 19px;
    }

    .slide-content p {
        font-size: 12px;
    }

    .slide-icon {
        font-size: 45px;
    }
}

@media (prefers-reduced-motion: reduce) {

    .slides {
        animation: none;
    }
}

</style>

</head>

<body>

<div class="slider">

    <div class="slides">

        <div class="slide">

            <div class="slide-content">

                <h2>📖 Learn Without Limits</h2>

                <p>
                    Understand complex subjects through
                    simple explanations and examples.
                </p>

            </div>

            <div class="slide-icon">🎓</div>

        </div>


        <div class="slide">

            <div class="slide-content">

                <h2>🧠 Make Knowledge Visual</h2>

                <p>
                    Discover concepts using diagrams,
                    flowcharts and visual learning.
                </p>

            </div>

            <div class="slide-icon">📊</div>

        </div>


        <div class="slide">

            <div class="slide-content">

                <h2>🚀 Learn. Practice. Improve.</h2>

                <p>
                    Explore educational videos and strengthen
                    your knowledge through practice.
                </p>

            </div>

            <div class="slide-icon">✨</div>

        </div>

    </div>

</div>

</body>
</html>
"""

components.html(
    slider_html,
    height=200,
    scrolling=False
)

st.write("")


# ==========================================
# LEARNING FEATURES
# ==========================================

st.html("""
<div class="section-heading">
    ✨ Explore Your Learning Experience
</div>
""")

col1, col2, col3 = st.columns(3)

with col1:

    with st.container(border=True):

        st.subheader("📖 Learn")

        st.write(
            "Understand difficult topics through "
            "simple explanations and examples."
        )

with col2:

    with st.container(border=True):

        st.subheader("📊 Visualize")

        st.write(
            "Explore academic concepts through "
            "diagrams and flowcharts."
        )

with col3:

    with st.container(border=True):

        st.subheader("🎥 Explore")

        st.write(
            "Discover educational videos and "
            "learning resources."
        )


st.divider()


# ==========================================
# POPULAR EDUCATIONAL TOPICS
# ==========================================

st.html("""
<div class="section-heading">
    🚀 Popular Topics to Explore
</div>
""")

if "question" not in st.session_state:
    st.session_state.question = ""
if "lesson_answer" not in st.session_state:
    st.session_state.lesson_answer = None
if "lesson_diagram" not in st.session_state:
    st.session_state.lesson_diagram = None
if "quiz_questions" not in st.session_state:
    st.session_state.quiz_questions = None
if "quiz_submitted" not in st.session_state:
    st.session_state.quiz_submitted = False
if "user_answers" not in st.session_state:
    st.session_state.user_answers = {}
if "quiz_topic" not in st.session_state:
    st.session_state.quiz_topic = ""
if "active_tab" not in st.session_state:
    st.session_state.active_tab = "Learn"

topics = [
    "Python Programming",
    "Artificial Intelligence",
    "Machine Learning",
    "Cryptography"
]

topic_columns = st.columns(4)

for index, topic in enumerate(topics):

    with topic_columns[index]:

        if st.button(
            topic,
            key=f"topic_{index}",
            use_container_width=True
        ):

            st.session_state.question = (
                f"Explain {topic} in detail"
            )

            st.rerun()


# ==========================================
# STUDENT QUESTION SECTION
# ==========================================

st.html("""
<div class="section-heading">
    💬 What Would You Like to Learn Today?
</div>
""")

with st.form("learning_form"):

    question = st.text_area(
        "Enter your academic question",
        value=st.session_state.question,
        placeholder=(
            "Example: Explain cryptography "
            "with real-world examples..."
        ),
        height=120
    )

    submitted = st.form_submit_button(
        "✨ Generate My Lesson",
        use_container_width=True
    )


# ==========================================
# GENERATE EDUCATIONAL LESSON
# ==========================================

if submitted:

    if not question.strip():

        st.warning(
            "Please enter an educational question."
        )

    else:

        accepted, message = check_education_question(question)

        if not accepted:

            st.warning(message)

        else:

            try:

                # Generate lesson

                with st.spinner(
                    "📚 StudyBuddy AI is preparing your lesson..."
                ):

                    st.session_state.lesson_answer = generate_with_retry(
                        get_ai_response,
                        question
                    )

                st.session_state.lesson_diagram = None
                try:

                    with st.spinner(
                        "✨ Creating your flowchart..."
                    ):

                        st.session_state.lesson_diagram = generate_with_retry(
                            get_diagram_response,
                            question
                        )

                except Exception:
                    pass

                st.session_state.question = question
                st.session_state.quiz_questions = None
                st.session_state.quiz_submitted = False
                st.session_state.user_answers = {}
                st.session_state.quiz_topic = ""
                st.rerun()

            except Exception as error:

                error_message = str(error)

                if (
                    "503" in error_message
                    or "UNAVAILABLE" in error_message
                ):

                    st.warning(
                        "🤖 Gemini is temporarily experiencing "
                        "high demand."
                    )

                    st.info(
                        "We tried again automatically, but the "
                        "service is still busy. Please try again "
                        "after a short wait."
                    )

                elif (
                    "429" in error_message
                    or "RESOURCE_EXHAUSTED" in error_message
                ):

                    st.warning(
                        "Gemini API usage limit reached. "
                        "Please check your API quota."
                    )

                else:

                    st.error(
                        "Unable to generate your lesson."
                    )

                    st.info(
                        "Please check your API configuration."
                    )

                with st.expander("Technical error details"):
                    st.code(error_message)


# Display lesson if present in session state
if st.session_state.lesson_answer:

    st.success("Your lesson is ready!")

    st.divider()

    st.subheader("📖 Your Learning Lesson")

    with st.container(border=True):
        st.markdown(st.session_state.lesson_answer)

    st.divider()

    st.subheader(
        "📊 Visual Learning - Topic Flowchart"
    )

    if st.session_state.lesson_diagram:
        show_flowchart(
            "Concept Flowchart",
            st.session_state.lesson_diagram
        )
    else:
        st.info("No flowchart was generated.")

    st.divider()

    st.subheader("🎥 Continue Learning")

    try:
        youtube_link = get_youtube_link(st.session_state.question)
        if youtube_link:
            st.link_button(
                "▶ Watch Educational Videos",
                youtube_link,
                use_container_width=True
            )
        else:
            st.info("No video recommendations available.")
    except Exception:
        st.info("Video recommendations are temporarily unavailable.")


# ==========================================
# PRACTICE QUIZ SECTION (Independent)
# ==========================================

st.divider()

st.subheader("🧠 Practice Quiz")

quiz_topic_input = st.text_input(
    "Enter a topic for your practice quiz",
    value=st.session_state.get("quiz_topic_input", st.session_state.question),
    placeholder="Example: Python Programming, Quantum Physics...",
    key="quiz_topic_input_box"
)

if st.button("✨ Generate Practice Quiz", use_container_width=True):
    if not quiz_topic_input.strip():
        st.warning("Please enter a topic for the quiz.")
    else:
        try:
            with st.spinner("🧠 Generating your 5-question practice quiz..."):
                st.session_state.quiz_questions = generate_with_retry(
                    get_quiz_questions,
                    quiz_topic_input
                )
                st.session_state.quiz_submitted = False
                st.session_state.user_answers = {}
                st.session_state.quiz_topic = quiz_topic_input
            st.success("Quiz generated successfully!")
            st.rerun()
        except Exception as e:
            st.warning("Could not generate quiz at this moment. Please check your API quota or try again.")

if st.session_state.quiz_questions:
    st.markdown(f"### 📝 Quiz on: *{st.session_state.quiz_topic}*")
    
    with st.form("practice_quiz_form"):
        for q_idx, q_item in enumerate(st.session_state.quiz_questions):
            st.markdown(f"**Question {q_idx + 1}: {q_item['question']}**")
            default_choice = st.session_state.user_answers.get(q_idx, q_item['options'][0])
            user_choice = st.radio(
                f"Select answer for question {q_idx + 1}",
                options=q_item['options'],
                index=q_item['options'].index(default_choice) if default_choice in q_item['options'] else 0,
                key=f"q_radio_{q_idx}"
            )
            st.session_state.user_answers[q_idx] = user_choice
            st.write("")

        quiz_submitted_btn = st.form_submit_button("📝 Submit Quiz Answers", use_container_width=True)
        if quiz_submitted_btn:
            st.session_state.quiz_submitted = True

    if st.session_state.quiz_submitted:
        score = 0
        total = len(st.session_state.quiz_questions)
        for q_idx, q_item in enumerate(st.session_state.quiz_questions):
            ans = st.session_state.user_answers.get(q_idx)
            if ans == q_item['correct_answer']:
                score += 1

        st.divider()
        st.markdown(f"### 🏆 Quiz Results: {score} / {total} Correct")

        for q_idx, q_item in enumerate(st.session_state.quiz_questions):
            ans = st.session_state.user_answers.get(q_idx)
            is_correct = (ans == q_item['correct_answer'])
            with st.container(border=True):
                st.markdown(f"**Q{q_idx + 1}: {q_item['question']}**")
                if is_correct:
                    st.success(f"Your answer: **{ans}** (Correct!)")
                else:
                    st.error(f"Your answer: **{ans}** | Correct answer: **{q_item['correct_answer']}**")
                st.info(f"💡 **Explanation:** {q_item['explanation']}")

        if st.button("🔄 Retake Quiz", use_container_width=True):
            st.session_state.quiz_questions = None
            st.session_state.quiz_submitted = False
            st.session_state.user_answers = {}
            st.rerun()


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.html("""
<div class="footer">

    📚 StudyBuddy AI

    <br>

    Learn • Visualize • Explore • Improve

    <br>

    Designed for curious minds ✨

</div>
""")
