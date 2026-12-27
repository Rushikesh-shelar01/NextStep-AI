
import sys
from pathlib import Path
import streamlit.components.v1 as components
import streamlit as st


PROJECT_DIR = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_DIR / "src"

if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

import db_manager
def disable_name_autocomplete():

    components.html(
        """
        <script>
        const inputs = window.parent.document.querySelectorAll("input");

        inputs.forEach((input) => {
            if (input.getAttribute("aria-label") === "Full Name") {
                input.setAttribute("autocomplete", "new-password");
                input.setAttribute("name", "nsai_student_full_name");
            }
        });
        </script>
        """,
        height=0,
    )

# --------------------------------------------------
# HELPER FUNCTIONS
# --------------------------------------------------

def _mode_index(value):
    options = ["Online", "Hybrid", "Onsite", "Flexible"]
    return options.index(value) if value in options else 0


def _experience_index(value):
    options = ["Beginner", "Intermediate", "Advanced"]
    return options.index(value) if value in options else 0


def _city_options():
    return [
        "Nashik",
        "Pune",
        "Mumbai",
        "Nagpur",
        "Chhatrapati Sambhajinagar",
        "Thane",
        "Navi Mumbai",
        "Kolhapur",
        "Delhi",
        "Bengaluru",
        "Hyderabad",
        "Chennai",
        "Kolkata",
        "Ahmedabad",
        "Remote",
    ]


# --------------------------------------------------
# STUDENT PROFILE PAGE
# --------------------------------------------------

def render_student_profile_page():

    # PREMIUM STUDENT PROFILE HEADER

    st.markdown(
        """
        <div class="profile-hero">
            <div class="profile-hero-tag">
                ✦ PERSONAL CAREER SPACE
            </div>
            <h1>Build Your Professional Identity</h1>
            <p>
                Manage your education, skills and career preferences
                to receive personalized opportunity recommendations.
            </p>
            <div class="profile-hero-footer">
                YOUR PROFILE • YOUR CAREER • YOUR NEXT STEP
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    create_tab, manage_tab = st.tabs(
        ["Create Profile", "Manage Profile"]
    )

    # ==================================================
    # CREATE PROFILE
    # ==================================================

    with create_tab:

        st.subheader("Create Your Student Profile")

        with st.form("create_student_profile_form"):

            # 01 — PERSONAL INFORMATION

            st.markdown(
                """
                <div class="profile-form-section">
                    <span>01 — PERSONAL INFORMATION</span>
                    <h3>Let's get to know you</h3>
                    <p>
                        Enter your basic details to create your
                        student identity.
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )

            full_name = st.text_input(
                "Full Name",
                 key="create_profile_full_name",
                placeholder="Enter your full name"
            )
            disable_name_autocomplete()
            education = st.text_input(
                "Education",
                placeholder="e.g. B.E. Computer Engineering",
            )

            # 02 — EDUCATION DETAILS

            st.markdown(
                """
                <div class="profile-form-section">
                    <span>02 — EDUCATION DETAILS</span>
                    <h3>Your learning background</h3>
                    <p>
                        Tell us about your academic journey and
                        education timeline.
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )

            col1, col2 = st.columns(2)

            with col1:

                passing_year = st.number_input(
                    "Passing Year",
                    1980,
                    2100,
                    2027,
                )

                career_gap = st.number_input(
                    "Career / Education Gap (months)",
                    0,
                    600,
                    0,
                )

                budget = st.number_input(
                    "Learning Budget (INR)",
                    min_value=0.0,
                    value=0.0,
                    step=500.0,
                )

            with col2:

                weekly_hours = st.number_input(
                    "Weekly Available Hours",
                    0.0,
                    168.0,
                    10.0,
                )

                city = st.selectbox(
                    "Preferred City",
                    ["Select City"] + _city_options(),
                    index=0,
                    key="create_profile_city",
                )

                mode = st.selectbox(
                    "Preferred Mode",
                    ["Online", "Hybrid", "Onsite", "Flexible"],
                    key="create_profile_mode",
                )

            # 03 — CAREER PREFERENCES

            st.markdown(
                """
                <div class="profile-form-section">
                    <span>03 — CAREER PREFERENCES</span>
                    <h3>Define your career direction</h3>
                    <p>
                        Choose your preferred learning environment
                        and career goals.
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )

            # 04 — SKILLS & EXPERIENCE

            st.markdown(
                """
                <div class="profile-form-section">
                    <span>04 — SKILLS & EXPERIENCE</span>
                    <h3>Showcase your capabilities</h3>
                    <p>
                        Share your current skills and experience level.
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )

            skills = st.text_area(
                "Current Skills",
                placeholder="Python, SQL, Machine Learning",
            )

            interest = st.text_input("Career Interest")

            target = st.text_input("Target Career")

            experience = st.selectbox(
                "Experience Level",
                ["Beginner", "Intermediate", "Advanced"],
                key="create_experience_level",
            )

            submitted = st.form_submit_button(
                "Save Student Profile",
                use_container_width=True,
            )

        # CREATE PROFILE SUBMISSION

        if submitted:

            if not full_name.strip() or not education.strip():

                st.error(
                    "Full Name and Education are required."
                )

            else:

                profile_data = {
                    "full_name": full_name.strip(),
                    "education": education.strip(),
                    "passing_year": int(passing_year),
                    "career_gap_months": int(career_gap),
                    "skills": skills.strip(),
                    "career_interest": interest.strip(),
                    "target_career": target.strip(),
                    "preferred_city": (
                        "" if city == "Select City" else city.strip()
                    ),
                    "preferred_mode": mode,
                    "budget_preference": float(budget),
                    "weekly_hours_available": float(weekly_hours),
                    "experience_level": experience,
                }

                try:

                    profile_id = db_manager.create_student_profile(
                        profile_data
                    )

                    st.success(
                        f"Profile saved successfully. Profile ID: {profile_id}"
                    )

                except (ValueError, TypeError) as error:

                    st.error(
                        f"Unable to save profile: {error}"
                    )

                except Exception as error:

                    st.error(
                        f"Database error: {error}"
                    )

    # ==================================================
    # MANAGE PROFILE
    # ==================================================

    with manage_tab:

        st.subheader("Manage Existing Profiles")

        try:

            profiles = db_manager.get_all_student_profiles()

        except Exception as error:

            st.error(
                f"Unable to load profiles: {error}"
            )
            return

        if not profiles:

            st.info(
                "No profiles found. Create a profile first."
            )
            return

        selected = st.selectbox(
            "Select Student Profile",
            profiles,
            format_func=lambda item: (
                f"#{item['profile_id']} - "
                f"{item.get('full_name') or 'Unnamed Student'}"
            ),
            key="manage_student_profile_selection",
        )

        profile_id = selected["profile_id"]

        st.caption(
            f"Profile ID: {profile_id} | "
            f"Created: {selected.get('created_at', 'Not available')}"
        )

        with st.form(f"update_profile_form_{profile_id}"):

            full_name = st.text_input(
                "Full Name",
                value=selected.get("full_name") or "",
            )
            disable_name_autocomplete()

            education = st.text_input(
                "Education",
                value=selected.get("education") or "",
            )

            col1, col2 = st.columns(2)

            with col1:

                passing_year = st.number_input(
                    "Passing Year",
                    1980,
                    2100,
                    int(selected.get("passing_year") or 2027),
                )

                career_gap = st.number_input(
                    "Career / Education Gap (months)",
                    0,
                    600,
                    int(selected.get("career_gap_months") or 0),
                )

                budget = st.number_input(
                    "Learning Budget (INR)",
                    min_value=0.0,
                    value=float(selected.get("budget_preference") or 0.0),
                    step=500.0,
                )

            with col2:

                weekly_hours = st.number_input(
                    "Weekly Available Hours",
                    0.0,
                    168.0,
                    float(selected.get("weekly_hours_available") or 10.0),
                )

                city_options = _city_options()

                current_city = selected.get("preferred_city") or ""

                if current_city and current_city not in city_options:
                    city_options.append(current_city)

                city_index = (
                    city_options.index(current_city)
                    if current_city in city_options
                    else 0
                )

                city = st.selectbox(
                    "Preferred City",
                    city_options,
                    index=city_index,
                    key=f"manage_profile_city_{profile_id}",
                )

                mode = st.selectbox(
                    "Preferred Mode",
                    ["Online", "Hybrid", "Onsite", "Flexible"],
                    index=_mode_index(
                        selected.get("preferred_mode")
                    ),
                    key=f"manage_profile_mode_{profile_id}",
                )

            # 03 — CAREER PREFERENCES

            st.markdown(
                """
                <div class="profile-form-section">
                    <span>03 — CAREER PREFERENCES</span>
                    <h3>Define your career direction</h3>
                    <p>
                        Choose your preferred learning environment
                        and career goals.
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )

            # 04 — SKILLS & EXPERIENCE

            st.markdown(
                """
                <div class="profile-form-section">
                    <span>04 — SKILLS & EXPERIENCE</span>
                    <h3>Showcase your capabilities</h3>
                    <p>
                        Share your current skills and experience level.
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )

            skills = st.text_area(
                "Current Skills",
                value=selected.get("skills") or "",
            )

            interest = st.text_input(
                "Career Interest",
                value=selected.get("career_interest") or "",
            )

            target = st.text_input(
                "Target Career",
                value=selected.get("target_career") or "",
            )

            experience_options = [
                "Beginner",
                "Intermediate",
                "Advanced",
            ]

            experience = st.selectbox(
                "Experience Level",
                experience_options,
                index=_experience_index(
                    selected.get("experience_level")
                ),
                key=f"manage_experience_level_{profile_id}",
            )

            update_submitted = st.form_submit_button(
                "Update Student Profile",
                use_container_width=True,
            )

        # UPDATE PROFILE SUBMISSION

        if update_submitted:

            if not full_name.strip() or not education.strip():

                st.error(
                    "Full Name and Education are required."
                )

            else:

                updates = {
                    "full_name": full_name.strip(),
                    "education": education.strip(),
                    "passing_year": int(passing_year),
                    "career_gap_months": int(career_gap),
                    "skills": skills.strip(),
                    "career_interest": interest.strip(),
                    "target_career": target.strip(),
                    "preferred_city": city.strip(),
                    "preferred_mode": mode,
                    "budget_preference": float(budget),
                    "weekly_hours_available": float(weekly_hours),
                    "experience_level": experience,
                }

                try:

                    success = db_manager.update_student_profile(
                        profile_id,
                        updates,
                    )

                    if success:

                        st.success(
                            "Student profile updated successfully."
                        )

                    else:

                        st.warning(
                            "No profile was updated."
                        )

                except (ValueError, TypeError) as error:

                    st.error(
                        f"Unable to update profile: {error}"
                    )

                except Exception as error:

                    st.error(
                        f"Database error: {error}"
                    )
