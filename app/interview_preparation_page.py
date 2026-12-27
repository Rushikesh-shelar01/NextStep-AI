import streamlit as st


def render_interview_preparation_page():

    # --------------------------------------------------
    # PREMIUM AI INTERVIEW ARENA
    # --------------------------------------------------

    st.html("""
    <style>
    .interview-hero {
        position: relative;
        overflow: hidden;
        padding: 38px 36px;
        margin: 8px 0 24px 0;
        border-radius: 26px;
        background:
            radial-gradient(
                circle at 90% 10%,
                rgba(57,198,232,0.30),
                transparent 32%
            ),
            linear-gradient(
                125deg,
                rgba(255,255,255,0.94),
                rgba(226,239,255,0.82),
                rgba(239,235,255,0.82)
            );
        border: 1px solid rgba(255,255,255,0.95);
        box-shadow: 0 16px 45px rgba(53,108,246,0.10);
        backdrop-filter: blur(22px);
    }

    .interview-hero-tag {
        color: #3988ed;
        font-size: 11px;
        font-weight: 850;
        letter-spacing: 2.2px;
        margin-bottom: 13px;
    }

    .interview-hero h1 {
        color: #172b4d !important;
        font-size: clamp(28px, 3vw, 40px);
        font-weight: 850;
        letter-spacing: -1.5px;
        margin: 0 0 12px 0;
    }

    .interview-hero p {
        color: #687791;
        font-size: 15px;
        line-height: 1.7;
        max-width: 720px;
        margin-bottom: 18px;
    }

    .interview-hero-footer {
        color: #5475a7;
        font-size: 10px;
        font-weight: 800;
        letter-spacing: 1.7px;
    }
    </style>

    <div class="interview-hero">
        <div class="interview-hero-tag">
            ✦ NEXTSTEP AI • INTELLIGENT INTERVIEW EXPERIENCE
        </div>

        <h1>Enter Your AI Interview Arena</h1>

        <p>
            Practice with personalized mock interviews,
            strengthen your technical knowledge and build
            the confidence to succeed in your dream career.
        </p>

        <div class="interview-hero-footer">
            PRACTICE • EVALUATE • IMPROVE • SUCCEED
        </div>
    </div>
    """)

    st.markdown(
        """
        <div class="interview-config-note">
            ✦ Your personalized AI interview preparation journey starts here.
            Configure your session and get ready to practice.
        </div>
        """,
        unsafe_allow_html=True,
    )

    # --------------------------------------------------
    # INTERVIEW CONFIGURATION
    # --------------------------------------------------

    st.markdown(
        """
        <div class="interview-section-heading">
            <span>01 — SESSION SETUP</span>
            <h3>Configure Your Interview</h3>
            <p>Customize your mock interview experience.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.container(border=True):

        st.markdown("**01. Select Your Job Role**")

        job_role = st.selectbox(
            "Preferred Job Role",
            [
                "AI / ML Intern",
                "Data Science Intern",
                "Python Developer Intern",
                "Data Analyst Intern",
            ],
            key="interview_job_role",
        )

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("**02. Interview Category**")

            interview_type = st.selectbox(
                "Interview Type",
                [
                    "Mixed Interview (Technical + HR + Aptitude)",
                    "Technical Interview",
                    "HR Interview",
                    "Aptitude Interview",
                ],
                key="interview_type",
            )

        with col2:
            st.markdown("**03. Interview Language**")

            language = st.selectbox(
                "Preferred Language",
                ["English", "Hindi", "Marathi"],
                index=0,
                key="interview_language",
            )

        st.divider()

        col3, col4 = st.columns(2)

        with col3:
            st.markdown("**04. Number of Questions**")

            total_questions = st.selectbox(
                "Choose Total Questions",
                [5, 10, 15, 20],
                index=2,
                key="interview_total_questions",
            )

        with col4:
            st.markdown("**05. Difficulty Level**")

            difficulty = st.selectbox(
                "Interview Difficulty",
                [
                    "Adaptive (Easy → Medium → Hard)",
                    "Easy",
                    "Medium",
                    "Hard",
                ],
                index=0,
                key="interview_difficulty",
            )

        st.divider()

        st.markdown("**06. Question Time Limit**")

        time_limit = 30

        metric_col1, metric_col2, metric_col3 = st.columns(3)

        with metric_col1:
            st.metric(
                label="Time Per Question",
                value=f"{time_limit} Seconds",
            )

        with metric_col2:
            st.metric(
                label="Total Questions",
                value=total_questions,
            )

        with metric_col3:
            st.metric(
                label="Interview Language",
                value=language,
            )

    # --------------------------------------------------
    # START INTERVIEW
    # --------------------------------------------------

    st.markdown(
        """
        <div class="interview-section-heading">
            <span>02 — READY TO BEGIN</span>
            <h3>Your Interview Starts Here</h3>
            <p>
                Review your configuration and start your
                personalized mock interview.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if st.button(
        "✦  Start AI Interview",
        use_container_width=True,
        type="primary",
        key="start_ai_interview",
    ):

        st.session_state["interview_config"] = {
            "job_role": job_role,
            "interview_type": interview_type,
            "language": language,
            "total_questions": total_questions,
            "difficulty": difficulty,
            "time_limit": time_limit,
        }

        st.session_state["interview_started"] = True

        st.rerun()
    # --------------------------------------------------


# INTERVIEW QUESTION FETCHING
# --------------------------------------------------


def get_interview_questions(
    job_role,
    interview_type,
    difficulty,
    total_questions,
    language="English",
):
    """Fetch suitable active questions from the question bank."""

    category_map = {
        "Technical Interview": ["Technical"],
        "HR Interview": ["HR"],
        "Aptitude Interview": ["Aptitude"],
        "Mixed Interview (Technical + HR + Aptitude)": [
            "Technical",
            "HR",
            "Aptitude",
        ],
    }

    if interview_type not in category_map:
        raise ValueError("Invalid interview type.")

    if difficulty == "Adaptive (Easy → Medium → Hard)":
        difficulties = ["Easy", "Medium", "Hard"]
    elif difficulty in {"Easy", "Medium", "Hard"}:
        difficulties = [difficulty]
    else:
        raise ValueError("Invalid difficulty.")

    categories = category_map[interview_type]

    category_placeholders = ", ".join("?" for _ in categories)
    difficulty_placeholders = ", ".join("?" for _ in difficulties)

    query = f"""
        SELECT
            question_id,
            job_role,
            interview_category,
            question_text,
            difficulty,
            expected_answer,
            topic
        FROM interview_question_bank
        WHERE job_role = ?
          AND language = ?
          AND is_active = 1
          AND interview_category IN ({category_placeholders})
          AND difficulty IN ({difficulty_placeholders})
        ORDER BY RANDOM()
        LIMIT ?
    """

    parameters = (
        job_role,
        language,
        *categories,
        *difficulties,
        total_questions,
    )

    with sqlite3.connect(DATABASE_FILE) as connection:
        connection.row_factory = sqlite3.Row

        rows = connection.execute(
            query,
            parameters,
        ).fetchall()

    return [dict(row) for row in rows]
