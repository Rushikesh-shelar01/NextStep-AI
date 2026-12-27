
import streamlit as st
import time

from db_manager import (
    get_interview_questions,
    create_interview_session,
    save_interview_response,
    get_interview_response,
    complete_interview_session,
)


QUESTION_TIME_LIMIT = 30


# --------------------------------------------------
# TIMER HELPERS
# --------------------------------------------------

def get_timer_key(session_id, index):
    return f"question_timer_started_{session_id}_{index}"


def get_expired_key(session_id, index):
    return f"question_timer_expired_{session_id}_{index}"


def start_new_question_timer():
    """Start a fresh 30-second timer whenever a question is displayed."""

    session_id = st.session_state.get("interview_session_id")
    index = st.session_state.get("current_question_index", 0)

    if not session_id:
        return

    st.session_state[get_timer_key(session_id, index)] = time.time()
    st.session_state[get_expired_key(session_id, index)] = False


# --------------------------------------------------
# INITIALIZE INTERVIEW
# --------------------------------------------------

def initialize_interview():

    config = st.session_state.get("interview_config")

    if not config:
        st.error("Interview configuration not found.")
        return False

    if "interview_questions" in st.session_state:
        return True

    questions = get_interview_questions(
        job_role=config["job_role"],
        interview_type=config["interview_type"],
        difficulty=config["difficulty"],
        total_questions=config["total_questions"],
        language="English",
    )

    if not questions:
        st.error("No interview questions available.")
        return False

    session_config = dict(config)
    session_config["total_questions"] = len(questions)

    session_id = create_interview_session(session_config)

    if not session_id:
        st.error("Unable to create interview session.")
        return False

    st.session_state["interview_session_id"] = session_id
    st.session_state["interview_questions"] = questions
    st.session_state["current_question_index"] = 0
    st.session_state["interview_answers"] = {}
    st.session_state["interview_completed"] = False

    # First question timer starts immediately.
    start_new_question_timer()

    return True


# --------------------------------------------------
# CURRENT QUESTION
# --------------------------------------------------

def get_current_question():

    questions = st.session_state.get("interview_questions", [])
    index = st.session_state.get("current_question_index", 0)

    if not questions or index < 0 or index >= len(questions):
        return None

    return questions[index]


# --------------------------------------------------
# SAVE CURRENT ANSWER
# --------------------------------------------------

def save_current_answer(answer):

    question = get_current_question()

    if question is None:
        return False

    session_id = st.session_state.get("interview_session_id")
    index = st.session_state.get("current_question_index", 0)

    if not session_id:
        return False

    question_number = index + 1

    started_at = st.session_state.get(
        get_timer_key(session_id, index)
    )

    if started_at is None:
        time_taken = 0
    else:
        time_taken = min(
            QUESTION_TIME_LIMIT,
            max(0, int(time.time() - started_at)),
        )

    try:
        response_id = save_interview_response(
            session_id=session_id,
            question_id=question["question_id"],
            question_number=question_number,
            question_text=question["question_text"],
            student_answer=answer,
            difficulty=question["difficulty"],
            time_taken=time_taken,
        )

        if response_id is None:
            return False

        st.session_state["interview_answers"][question_number] = answer

        return True

    except Exception as error:
        st.error(f"Unable to save your answer: {error}")
        return False


# --------------------------------------------------
# LOAD CURRENT ANSWER
# --------------------------------------------------

def load_current_answer():

    index = st.session_state.get("current_question_index", 0)
    question_number = index + 1

    answers = st.session_state.get("interview_answers", {})

    if question_number in answers:
        return answers[question_number]

    session_id = st.session_state.get("interview_session_id")

    if session_id:
        try:
            response = get_interview_response(
                session_id,
                question_number,
            )

            if response:
                answer = response.get("student_answer") or ""
                answers[question_number] = answer
                return answer

        except Exception as error:
            st.error(f"Unable to retrieve saved answer: {error}")

    return ""


# --------------------------------------------------
# CHECK ALL ANSWERS
# --------------------------------------------------

def all_questions_answered():

    total = len(st.session_state.get("interview_questions", []))
    session_id = st.session_state.get("interview_session_id")

    if not session_id:
        return False

    for question_number in range(1, total + 1):

        answer = st.session_state.get(
            "interview_answers", {}
        ).get(question_number, "")

        if not str(answer).strip():

            try:
                response = get_interview_response(
                    session_id,
                    question_number,
                )

                if response:
                    answer = response.get("student_answer") or ""

            except Exception:
                return False

        if not str(answer).strip():
            return False

    return True


# --------------------------------------------------
# QUESTION COUNTDOWN TIMER
# --------------------------------------------------

@st.fragment(run_every="1s")
def render_question_timer(session_id, index, question_key):

    timer_key = get_timer_key(session_id, index)
    expired_key = get_expired_key(session_id, index)

    started_at = st.session_state.get(timer_key)

    if started_at is None:
        st.error("Question timer could not be started.")
        return

    elapsed = int(time.time() - started_at)
    remaining = max(0, QUESTION_TIME_LIMIT - elapsed)

    st.metric(
        "⏱️ Time Remaining",
        f"00:{remaining:02d}",
    )

    if remaining == 0:

        if not st.session_state.get(expired_key, False):

            answer = st.session_state.get(question_key, "")

            if save_current_answer(answer):
                st.session_state[expired_key] = True
                st.rerun()
            else:
                st.error("Time is up, but your answer could not be saved.")
                return

        st.warning("⏰ Time is up! Your answer has been saved.")


# --------------------------------------------------
# NAVIGATE TO NEXT QUESTION
# --------------------------------------------------

def go_to_next_question(answer):

    if not save_current_answer(answer):
        st.error("Unable to save your answer. Please try again.")
        return False

    current_index = st.session_state["current_question_index"]
    total_questions = len(st.session_state["interview_questions"])

    if current_index + 1 >= total_questions:

        if not all_questions_answered():
            st.warning(
                "Some questions are unanswered. "
                "Please answer all questions before finishing the interview."
            )
            return False

        session_id = st.session_state["interview_session_id"]

        try:
            completed = complete_interview_session(session_id)

        except Exception as error:
            st.error(f"Unable to complete interview: {error}")
            return False

        if not completed:
            st.error(
                "Interview could not be completed. "
                "Please verify that all answers are saved."
            )
            return False

        st.session_state["interview_completed"] = True
        return True

    st.session_state["current_question_index"] += 1

    # New question gets a fresh 30-second timer.
    start_new_question_timer()

    return True


# --------------------------------------------------
# NAVIGATE TO PREVIOUS QUESTION
# --------------------------------------------------

def go_to_previous_question(answer):

    current_index = st.session_state.get("current_question_index", 0)

    if current_index <= 0:
        return False

    if not save_current_answer(answer):
        st.error("Unable to save your answer. Please try again.")
        return False

    st.session_state["current_question_index"] -= 1

    # Previous question also gets a fresh 30-second timer.
    start_new_question_timer()

    return True


# --------------------------------------------------
# RENDER INTERVIEW ENGINE
# --------------------------------------------------

def render_interview_engine():

    if not initialize_interview():
        return

    if st.session_state.get("interview_completed"):
        st.success("Interview completed successfully!")
        st.info("Your answers have been saved.")
        return

    question = get_current_question()

    if question is None:
        st.error("Unable to load interview question.")
        return

    config = st.session_state["interview_config"]
    index = st.session_state["current_question_index"]
    total = len(st.session_state["interview_questions"])
    session_id = st.session_state["interview_session_id"]

    st.title("🎯 AI Mock Interview")

    st.progress((index + 1) / total)

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Question", f"{index + 1} / {total}")

    with col2:
        st.metric("Difficulty", question["difficulty"])

    st.divider()

    category = question.get(
        "interview_category",
        question.get("category", question.get("topic", "General")),
    )

    st.caption(f'{config["job_role"]} • {category}')

    st.subheader(question["question_text"])

    question_key = f"answer_{session_id}_{index}"

    if question_key not in st.session_state:
        st.session_state[question_key] = load_current_answer()

    # Countdown starts as soon as this question is displayed.
    render_question_timer(
        session_id,
        index,
        question_key,
    )

    answer = st.text_area(
        "Your Answer",
        height=180,
        key=question_key,
        placeholder="Type your answer here...",
    )

    st.caption(
        "Your answer is saved when you navigate to another question."
    )

    col_previous, col_next = st.columns(2)

    with col_previous:

        if st.button(
            "⬅ Previous",
            disabled=(index == 0),
            use_container_width=True,
        ):

            if go_to_previous_question(answer):
                st.rerun()

    with col_next:

        button_label = (
            "Finish Interview"
            if index == total - 1
            else "Save & Next ➜"
        )

        if st.button(
            button_label,
            type="primary",
            use_container_width=True,
        ):

            if go_to_next_question(answer):
                st.rerun()
