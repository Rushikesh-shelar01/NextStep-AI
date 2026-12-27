
import sqlite3
from pathlib import Path


DATABASE_FILE = (
    Path(__file__).resolve().parents[1]
    / "database"
    / "nextstep_ai.db"
)


ALLOWED_PROFILE_FIELDS = {
    "full_name",
    "education",
    "passing_year",
    "career_gap_months",
    "age",
    "skills",
    "career_interest",
    "target_career",
    "preferred_city",
    "preferred_mode",
    "budget_preference",
    "weekly_hours_available",
    "experience_level",
}


# --------------------------------------------------
# STUDENT PROFILE FUNCTIONS
# --------------------------------------------------

def create_student_profile(profile_data):
    """Create a student profile and return its generated ID."""

    if not isinstance(profile_data, dict):
        raise TypeError("Profile data must be a dictionary.")

    if not isinstance(profile_data.get("education"), str):
        raise ValueError("Education is required.")

    if not profile_data["education"].strip():
        raise ValueError("Education cannot be empty.")

    if not profile_data:
        raise ValueError("Profile data cannot be empty.")

    unknown_fields = set(profile_data) - ALLOWED_PROFILE_FIELDS

    if unknown_fields:
        raise ValueError(f"Unknown fields: {unknown_fields}")

    columns = list(profile_data.keys())
    placeholders = ", ".join(["?"] * len(columns))
    column_names = ", ".join(columns)
    values = [profile_data[column] for column in columns]

    query = f"""
        INSERT INTO student_profiles ({column_names})
        VALUES ({placeholders})
    """

    with sqlite3.connect(DATABASE_FILE) as connection:
        cursor = connection.cursor()
        cursor.execute(query, values)
        return cursor.lastrowid


def get_student_profile(profile_id):
    """Retrieve one student profile using its ID."""

    with sqlite3.connect(DATABASE_FILE) as connection:
        connection.row_factory = sqlite3.Row

        result = connection.execute(
            "SELECT * FROM student_profiles WHERE profile_id = ?",
            (profile_id,),
        ).fetchone()

        return dict(result) if result else None


def update_student_profile(profile_id, updates):
    """Update permitted fields of an existing student profile."""

    if not isinstance(updates, dict) or not updates:
        raise ValueError("Provide at least one field to update.")

    unknown_fields = set(updates) - ALLOWED_PROFILE_FIELDS

    if unknown_fields:
        raise ValueError(f"Unknown fields: {unknown_fields}")

    assignments = ", ".join(
        f"{field} = ?" for field in updates
    )

    query = f"""
        UPDATE student_profiles
        SET {assignments},
            updated_at = CURRENT_TIMESTAMP
        WHERE profile_id = ?
    """

    values = list(updates.values()) + [profile_id]

    with sqlite3.connect(DATABASE_FILE) as connection:
        cursor = connection.cursor()
        cursor.execute(query, values)
        return cursor.rowcount > 0


def get_all_student_profiles():
    """Retrieve all student profiles, newest first."""

    with sqlite3.connect(DATABASE_FILE) as connection:
        connection.row_factory = sqlite3.Row

        rows = connection.execute("""
            SELECT *
            FROM student_profiles
            ORDER BY profile_id DESC
        """).fetchall()

        return [dict(row) for row in rows]


# --------------------------------------------------
# INTERVIEW DATABASE TABLES
# --------------------------------------------------

def create_interview_tables():
    """Create database tables required for Interview Preparation."""

    with sqlite3.connect(DATABASE_FILE) as connection:
        connection.execute("PRAGMA foreign_keys = ON")

        connection.execute("""
            CREATE TABLE IF NOT EXISTS interview_question_bank (
                question_id INTEGER PRIMARY KEY AUTOINCREMENT,
                job_role TEXT NOT NULL,
                interview_category TEXT NOT NULL,
                question_text TEXT NOT NULL,
                difficulty TEXT NOT NULL,
                language TEXT NOT NULL DEFAULT 'English',
                expected_answer TEXT,
                topic TEXT,
                is_active INTEGER DEFAULT 1,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS interview_sessions (
                session_id INTEGER PRIMARY KEY AUTOINCREMENT,
                profile_id INTEGER,
                job_role TEXT NOT NULL,
                interview_type TEXT NOT NULL,
                language TEXT NOT NULL,
                total_questions INTEGER NOT NULL,
                difficulty TEXT NOT NULL,
                time_limit INTEGER NOT NULL DEFAULT 30,
                status TEXT NOT NULL DEFAULT 'in_progress',
                total_score REAL DEFAULT 0,
                percentage REAL DEFAULT 0,
                started_at TEXT DEFAULT CURRENT_TIMESTAMP,
                completed_at TEXT,
                FOREIGN KEY (profile_id)
                    REFERENCES student_profiles(profile_id)
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS interview_responses (
                response_id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id INTEGER NOT NULL,
                question_id INTEGER,
                question_number INTEGER NOT NULL,
                question_text TEXT NOT NULL,
                student_answer TEXT,
                difficulty TEXT,
                score REAL DEFAULT 0,
                feedback TEXT,
                time_taken INTEGER DEFAULT 0,
                answered_at TEXT DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (session_id)
                    REFERENCES interview_sessions(session_id),
                FOREIGN KEY (question_id)
                    REFERENCES interview_question_bank(question_id)
            )
        """)

    return True


# --------------------------------------------------
# INTERVIEW QUESTION BANK IMPORT
# --------------------------------------------------

def import_interview_questions(question_groups):
    """Safely import interview questions without duplicates."""

    required_fields = {
        "category",
        "difficulty",
        "topic",
        "question",
        "expected_answer",
    }

    allowed_categories = {"Technical", "HR", "Aptitude"}
    allowed_difficulties = {"Easy", "Medium", "Hard"}

    if not isinstance(question_groups, dict) or not question_groups:
        raise ValueError("Question groups must be a non-empty dictionary.")

    prepared_questions = []
    incoming_keys = set()

    for job_role, questions in question_groups.items():

        if not isinstance(job_role, str) or not job_role.strip():
            raise ValueError("Invalid job role.")

        if not isinstance(questions, list):
            raise TypeError(
                f"Questions for {job_role} must be a list."
            )

        for question in questions:

            if not isinstance(question, dict):
                raise TypeError(
                    "Every question must be a dictionary."
                )

            missing = required_fields - set(question)

            if missing:
                raise ValueError(
                    f"Missing fields in {job_role}: {missing}"
                )

            for field in required_fields:
                value = question[field]

                if not isinstance(value, str) or not value.strip():
                    raise ValueError(
                        f"Invalid {field} in {job_role}."
                    )

            category = question["category"].strip()
            difficulty = question["difficulty"].strip()

            if category not in allowed_categories:
                raise ValueError(f"Invalid category: {category}")

            if difficulty not in allowed_difficulties:
                raise ValueError(f"Invalid difficulty: {difficulty}")

            question_text = " ".join(
                question["question"].strip().lower().split()
            )

            unique_key = (
                job_role.strip().casefold(),
                category.casefold(),
                difficulty.casefold(),
                question_text,
                "english",
            )

            if unique_key in incoming_keys:
                raise ValueError(
                    f"Duplicate question in import data: "
                    f"{question['question']}"
                )

            incoming_keys.add(unique_key)

            prepared_questions.append((
                job_role.strip(),
                category,
                question["question"].strip(),
                difficulty,
                "English",
                question["expected_answer"].strip(),
                question["topic"].strip(),
            ))

    create_interview_tables()

    inserted_count = 0
    skipped_count = 0

    with sqlite3.connect(DATABASE_FILE) as connection:
        connection.execute("PRAGMA foreign_keys = ON")

        existing_rows = connection.execute("""
            SELECT
                job_role,
                interview_category,
                question_text,
                difficulty,
                language
            FROM interview_question_bank
        """).fetchall()

        existing_keys = set()

        for row in existing_rows:
            existing_keys.add((
                row[0].strip().casefold(),
                row[1].strip().casefold(),
                row[3].strip().casefold(),
                " ".join(row[2].strip().lower().split()),
                row[4].strip().casefold(),
            ))

        for record in prepared_questions:

            (
                job_role,
                category,
                question_text,
                difficulty,
                language,
                expected_answer,
                topic,
            ) = record

            unique_key = (
                job_role.casefold(),
                category.casefold(),
                difficulty.casefold(),
                " ".join(question_text.lower().split()),
                language.casefold(),
            )

            if unique_key in existing_keys:
                skipped_count += 1
                continue

            connection.execute("""
                INSERT INTO interview_question_bank (
                    job_role,
                    interview_category,
                    question_text,
                    difficulty,
                    language,
                    expected_answer,
                    topic,
                    is_active
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, 1)
            """, record)

            existing_keys.add(unique_key)
            inserted_count += 1

    return {
        "total_received": len(prepared_questions),
        "inserted": inserted_count,
        "skipped": skipped_count,
        "status": "SUCCESS",
    }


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

    if (
        isinstance(total_questions, bool)
        or not isinstance(total_questions, int)
        or total_questions <= 0
    ):
        raise ValueError(
            "Total questions must be a positive integer."
        )

    normalized_difficulty = (
        difficulty.strip().casefold()
        if isinstance(difficulty, str)
        else ""
    )

    if normalized_difficulty.startswith("adaptive"):
        difficulties = ["Easy", "Medium", "Hard"]

    elif normalized_difficulty in {"easy", "medium", "hard"}:
        difficulties = [difficulty.strip().capitalize()]

    else:
        raise ValueError(f"Invalid difficulty: {difficulty}")

    categories = category_map[interview_type]

    category_placeholders = ", ".join(
        "?" for _ in categories
    )

    difficulty_placeholders = ", ".join(
        "?" for _ in difficulties
    )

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


# --------------------------------------------------
# INTERVIEW SESSION MANAGEMENT
# --------------------------------------------------

def create_interview_session(config, profile_id=None):
    """Create a new interview session and return its ID."""

    required_fields = {
        "job_role",
        "interview_type",
        "language",
        "total_questions",
        "difficulty",
        "time_limit",
    }

    if not isinstance(config, dict):
        raise TypeError("Interview configuration must be a dictionary.")

    missing_fields = required_fields - set(config)

    if missing_fields:
        raise ValueError(
            f"Missing interview configuration: {missing_fields}"
        )

    if (
        not isinstance(config["job_role"], str)
        or not config["job_role"].strip()
    ):
        raise ValueError("Invalid job role.")

    if (
        not isinstance(config["total_questions"], int)
        or isinstance(config["total_questions"], bool)
        or config["total_questions"] <= 0
    ):
        raise ValueError("Invalid total question count.")

    if (
        not isinstance(config["time_limit"], int)
        or isinstance(config["time_limit"], bool)
        or config["time_limit"] <= 0
    ):
        raise ValueError("Invalid time limit.")

    create_interview_tables()

    with sqlite3.connect(DATABASE_FILE) as connection:
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO interview_sessions (
                profile_id,
                job_role,
                interview_type,
                language,
                total_questions,
                difficulty,
                time_limit,
                status
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, 'in_progress')
        """, (
            profile_id,
            config["job_role"],
            config["interview_type"],
            config["language"],
            config["total_questions"],
            config["difficulty"],
            config["time_limit"],
        ))

        return cursor.lastrowid


def complete_interview_session(session_id):
    """
    Complete a session only when all question numbers have saved responses.
    """

    with sqlite3.connect(DATABASE_FILE) as connection:
        cursor = connection.cursor()

        session = cursor.execute("""
            SELECT total_questions, status
            FROM interview_sessions
            WHERE session_id = ?
        """, (session_id,)).fetchone()

        if not session:
            return False

        total_questions, status = session

        if status == "completed":
            return True

        if status != "in_progress":
            return False

        saved_count = cursor.execute("""
            SELECT COUNT(DISTINCT question_number)
            FROM interview_responses
            WHERE session_id = ?
        """, (session_id,)).fetchone()[0]

        if saved_count < total_questions:
            return False

        cursor.execute("""
            UPDATE interview_sessions
            SET status = 'completed',
                completed_at = CURRENT_TIMESTAMP
            WHERE session_id = ?
              AND status = 'in_progress'
        """, (session_id,))

        return cursor.rowcount == 1


# --------------------------------------------------
# SAVE OR UPDATE INTERVIEW ANSWER
# --------------------------------------------------

def save_interview_response(
    session_id,
    question_id,
    question_number,
    question_text,
    student_answer,
    difficulty,
    time_taken=0,
):
    """Save or update an answer without creating duplicate rows."""

    if not isinstance(student_answer, str):
        raise TypeError("Student answer must be text.")

    if not isinstance(question_text, str) or not question_text.strip():
        raise ValueError("Question text cannot be empty.")

    if (
        not isinstance(question_number, int)
        or isinstance(question_number, bool)
        or question_number <= 0
    ):
        raise ValueError("Invalid question number.")

    if (
        not isinstance(time_taken, int)
        or isinstance(time_taken, bool)
        or time_taken < 0
    ):
        raise ValueError("Invalid time taken.")

    with sqlite3.connect(DATABASE_FILE) as connection:
        cursor = connection.cursor()

        session = cursor.execute("""
            SELECT status
            FROM interview_sessions
            WHERE session_id = ?
        """, (session_id,)).fetchone()

        if not session:
            raise ValueError("Interview session not found.")

        if session[0] != "in_progress":
            raise ValueError("Interview session is not active.")

        existing = cursor.execute("""
            SELECT response_id
            FROM interview_responses
            WHERE session_id = ?
              AND question_number = ?
            ORDER BY response_id DESC
            LIMIT 1
        """, (
            session_id,
            question_number,
        )).fetchone()

        if existing:
            response_id = existing[0]

            cursor.execute("""
                UPDATE interview_responses
                SET question_id = ?,
                    question_text = ?,
                    student_answer = ?,
                    difficulty = ?,
                    time_taken = ?,
                    answered_at = CURRENT_TIMESTAMP
                WHERE response_id = ?
            """, (
                question_id,
                question_text,
                student_answer,
                difficulty,
                time_taken,
                response_id,
            ))

            return response_id

        cursor.execute("""
            INSERT INTO interview_responses (
                session_id,
                question_id,
                question_number,
                question_text,
                student_answer,
                difficulty,
                time_taken
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            session_id,
            question_id,
            question_number,
            question_text,
            student_answer,
            difficulty,
            time_taken,
        ))

        return cursor.lastrowid


# --------------------------------------------------
# RETRIEVE SAVED INTERVIEW ANSWER
# --------------------------------------------------

def get_interview_response(session_id, question_number):
    """Retrieve a previously saved answer."""

    with sqlite3.connect(DATABASE_FILE) as connection:
        connection.row_factory = sqlite3.Row

        row = connection.execute("""
            SELECT *
            FROM interview_responses
            WHERE session_id = ?
              AND question_number = ?
            ORDER BY response_id DESC
            LIMIT 1
        """, (
            session_id,
            question_number,
        )).fetchone()

        return dict(row) if row else None
