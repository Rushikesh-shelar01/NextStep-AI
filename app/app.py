
import streamlit as st
import pandas as pd
import os
import textwrap

# --------------------------------------------------
# PREMIUM LIQUID THEME LOADER
# --------------------------------------------------

def load_liquid_theme():
    theme_path = os.path.join(
        os.path.dirname(os.path.dirname(__file__)),
        "assets",
        "liquid_theme.css",
    )

    with open(theme_path, "r", encoding="utf-8") as file:
        css = file.read()

    st.markdown(
        f"<style>{css}</style>",
        unsafe_allow_html=True,
    )


# --------------------------------------------------
# HTML RENDER HELPER — FIX FOR RAW HTML DISPLAY
# --------------------------------------------------

def render_html(content):
    cleaned_content = textwrap.dedent(content).strip()
    st.html(cleaned_content)


# --------------------------------------------------
# MODULE IMPORTS
# --------------------------------------------------

from semantic_search import (
    load_semantic_model,
    encode_opportunities,
    search_opportunities,
)

from student_profile_page import render_student_profile_page
from interview_preparation_page import render_interview_preparation_page
from interview_engine import render_interview_engine


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="NextStep AI",
    page_icon="🎯",
    layout="wide",
)

load_liquid_theme()


# --------------------------------------------------
# EXPLORE PAGE CUSTOM CSS — PRESERVED
# --------------------------------------------------

st.markdown(
    """
<style>

/* Explore hero */
.explore-hero {
    background: linear-gradient(120deg, #101c36, #2563eb);
    padding: 32px;
    border-radius: 16px;
    margin-bottom: 24px;
    color: #ffffff;
}

.explore-hero h1 {
    color: #ffffff !important;
    font-size: 2.1rem !important;
    margin-bottom: 8px;
}

.explore-hero p {
    color: #dbeafe !important;
    font-size: 1rem;
    margin-bottom: 0;
}

/* Search panel */
.explore-search-panel {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 14px;
    padding: 22px;
    margin-bottom: 20px;
}

/* Filter panel */
.explore-filter-panel {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 14px;
    padding: 20px;
    margin-bottom: 20px;
}

/* Opportunity cards */
.opportunity-card {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 14px;
    padding: 22px;
    margin-bottom: 16px;
    transition: box-shadow 0.2s ease,
                border-color 0.2s ease;
}

.opportunity-card:hover {
    border-color: #93c5fd;
    box-shadow: 0 5px 18px rgba(15, 23, 42, 0.07);
}

/* Explore opportunity card enhancements */
[data-testid="stVerticalBlockBorderWrapper"] {
    transition: border-color 0.2s ease,
                box-shadow 0.2s ease;
}

[data-testid="stVerticalBlockBorderWrapper"]:hover {
    border-color: #93c5fd !important;
    box-shadow: 0 5px 18px rgba(15, 23, 42, 0.07);
}

[data-testid="stVerticalBlockBorderWrapper"] h3 {
    color: #14213d !important;
    font-weight: 700 !important;
}

[data-testid="stVerticalBlockBorderWrapper"] hr {
    margin: 0.8rem 0;
}

/* Opportunity metadata */
.opportunity-meta {
    color: #64748b;
    font-size: 0.9rem;
}

/* Verification label */
.verification-label {
    display: inline-block;
    background: #dcfce7;
    color: #166534;
    padding: 5px 10px;
    border-radius: 20px;
    font-size: 0.78rem;
    font-weight: 600;
}

/* Results summary */
.explore-results {
    background: #eff6ff;
    border: 1px solid #dbeafe;
    border-radius: 10px;
    padding: 12px 16px;
    margin: 16px 0;
    color: #1e40af;
    font-weight: 600;
}

/* Mobile responsive styling */
@media (max-width: 768px) {
    .explore-hero {
        padding: 22px;
    }

    .explore-hero h1 {
        font-size: 1.65rem !important;
    }

    .explore-search-panel,
    .explore-filter-panel,
    .opportunity-card {
        padding: 15px;
    }
}

</style>
""",
    unsafe_allow_html=True,
)


# --------------------------------------------------
# LOAD DATASET
# --------------------------------------------------

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

DATA_PATH = os.path.join(
    BASE_DIR,
    "data",
    "nextstep_ai_final_ui_dataset.csv",
)


@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)


df = load_data()


# --------------------------------------------------
# SEMANTIC SEARCH — CACHED MODEL AND EMBEDDINGS
# --------------------------------------------------

@st.cache_resource
def get_semantic_model():
    return load_semantic_model()


@st.cache_data(show_spinner="Preparing Smart Search...")
def get_opportunity_embeddings(dataframe, _model):
    return encode_opportunities(dataframe, _model)


# --------------------------------------------------
# HELPER FUNCTION
# --------------------------------------------------

def display_value(value, fallback="Not disclosed"):

    if pd.isna(value) or str(value).strip() == "":
        return fallback

    return str(value).strip()


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "navigation_page" not in st.session_state:
    st.session_state["navigation_page"] = "Home"

if "category_filter" not in st.session_state:
    st.session_state["category_filter"] = "All Categories"


# --------------------------------------------------
# CATEGORY DATA
# --------------------------------------------------

categories = [
    "Internships",
    "Hackathons",
    "Courses & Training",
    "Workshops & Masterclasses",
    "Competitions",
    "Projects",
]

category_counts = df["display_category"].value_counts()


# --------------------------------------------------
# PREMIUM TOP NAVIGATION
# --------------------------------------------------

navigation_options = [
    "Home",
    "Explore Opportunities",
    "Student Profile",
    "Interview Preparation",
    "About",
]

nav_cols = st.columns([1.5, 0.8, 1.8, 1.4, 2.0, 0.7])


# BRANDING — HTML RENDER FIX APPLIED

with nav_cols[0]:

    render_html(
        """
        <div style="display:flex; align-items:center; gap:10px; padding:4px 0;">
            <div style="
                width:42px;
                height:42px;
                border-radius:14px;
                background:linear-gradient(135deg,#356cf6,#39c6e8);
                display:flex;
                align-items:center;
                justify-content:center;
                color:white;
                font-size:25px;
                font-weight:900;
                box-shadow:0 5px 16px rgba(53,108,246,0.25);
            ">
                N
            </div>

            <div style="line-height:1.15;">
                <div style="
                    font-size:22px;
                    font-weight:850;
                    letter-spacing:-0.8px;
                    color:#172b4d;
                ">
                    NextStep <span style="color:#3988ed;">AI</span>
                </div>

                <div style="
                    font-size:9px;
                    font-weight:700;
                    letter-spacing:1.7px;
                    color:#71819a;
                    margin-top:5px;
                ">
                    DISCOVER • LEARN • GROW
                </div>
            </div>
        </div>
        """
    )


# NAVIGATION BUTTONS

for index, option in enumerate(navigation_options):

    with nav_cols[index + 1]:

        if st.button(
            option,
            key=f"top_navigation_{index}",
            type=(
                "primary"
                if st.session_state["navigation_page"] == option
                else "secondary"
            ),
            use_container_width=True,
        ):

            st.session_state["navigation_page"] = option
            st.rerun()


# --------------------------------------------------
# CURRENT PAGE
# --------------------------------------------------

page = st.session_state["navigation_page"]

if st.session_state.get("interview_started", False):
    page = "Interview Screen"

st.divider()


# --------------------------------------------------
# HOME PAGE
# --------------------------------------------------

if page == "Home":

    render_html(
        """
        <style>
        .home-hero {
            background: linear-gradient(120deg, #101c36, #1e40af);
            padding: 38px 36px;
            border-radius: 18px;
            color: white;
            margin-bottom: 24px;
        }

        .home-hero h1 {
            color: white !important;
            font-size: 2.25rem !important;
            margin-bottom: 10px;
        }

        .home-hero p {
            color: #dbeafe !important;
            font-size: 1.05rem;
            margin-bottom: 0;
        }

        .home-hero-tag {
            display: inline-block;
            background: rgba(255,255,255,0.14);
            color: #dbeafe;
            padding: 6px 12px;
            border-radius: 20px;
            font-size: 0.82rem;
            margin-bottom: 14px;
        }
        </style>

        <div class="home-hero">
            <div class="home-hero-tag">YOUR NEXT STEP STARTS HERE</div>

            <h1>Discover. Learn. Grow.</h1>

            <p>
                Find internships, hackathons, courses, workshops
                and opportunities that help move your career forward.
            </p>
        </div>
        """
    )

    if st.button(
        "Explore All Opportunities →",
        key="home_browse_all",
        type="primary",
    ):

        st.session_state["category_filter"] = "All Categories"
        st.session_state["navigation_page"] = "Explore Opportunities"
        st.rerun()

    # DASHBOARD OVERVIEW

    st.subheader("Your Opportunity Dashboard")

    total_opportunities = len(df)

    active_categories = sum(
        int(category_counts.get(category, 0)) > 0
        for category in categories
    )

    total_locations = df["location"].nunique()
    total_modes = df["mode"].nunique()

    metric_cols = st.columns(4)

    with metric_cols[0]:
        st.metric("Total Opportunities", total_opportunities)

    with metric_cols[1]:
        st.metric("Active Categories", active_categories)

    with metric_cols[2]:
        st.metric("Locations", total_locations)

    with metric_cols[3]:
        st.metric("Learning Modes", total_modes)

    st.divider()

    # CATEGORY EXPLORER

    st.header("Explore Opportunities")

    st.write(
        "Choose an opportunity category to discover relevant listings."
    )

    category_icons = {
        "Internships": "💼",
        "Hackathons": "💻",
        "Courses & Training": "📚",
        "Workshops & Masterclasses": "🎓",
        "Competitions": "🏆",
        "Projects": "🚀",
    }

    cols = st.columns(3)

    for index, category in enumerate(categories):

        count = int(category_counts.get(category, 0))
        category_icon = category_icons.get(category, "✨")

        with cols[index % 3]:

            with st.container(border=True):

                st.subheader(f"{category_icon} {category}")
                st.metric("Available Listings", count)

                if count == 0:
                    st.caption("No current listings available")
                else:
                    st.caption("Explore available opportunities")

                if st.button(
                    "Explore →",
                    key=f"explore_{index}",
                    use_container_width=True,
                ):

                    st.session_state["category_filter"] = category
                    st.session_state["navigation_page"] = "Explore Opportunities"
                    st.rerun()

    st.divider()

    st.caption(
        "NextStep AI | Discover opportunities. Build skills. Shape your future."
    )


# --------------------------------------------------
# EXPLORE OPPORTUNITIES PAGE
# --------------------------------------------------

elif page == "Explore Opportunities":

    # HERO SECTION — HTML RENDER FIX APPLIED

    render_html(
        """
        <style>
        .home-hero {
            position: relative;
            overflow: hidden;
            background:
                radial-gradient(
                    circle at 85% 15%,
                    rgba(111, 180, 255, 0.30),
                    transparent 32%
                ),
                linear-gradient(
                    120deg,
                    rgba(255,255,255,0.94),
                    rgba(225,240,255,0.82),
                    rgba(239,234,255,0.88)
                );
            padding: 42px 40px;
            border: 1px solid rgba(255,255,255,0.9);
            border-radius: 26px;
            box-shadow: 0 18px 50px rgba(53,108,246,0.10);
            margin-bottom: 24px;
        }

        .home-hero-tag {
            display: inline-block;
            background: rgba(53,108,246,0.09);
            color: #356cf6;
            padding: 7px 14px;
            border-radius: 30px;
            font-size: 0.78rem;
            font-weight: 700;
            letter-spacing: 1px;
            margin-bottom: 16px;
        }

        .home-hero h1 {
            color: #172b4d !important;
            font-size: clamp(2.2rem, 4vw, 3.1rem) !important;
            font-weight: 800 !important;
            letter-spacing: -1.8px;
            margin-bottom: 12px;
        }

        .home-hero p {
            color: #586b89 !important;
            font-size: 1.08rem;
            line-height: 1.7;
            max-width: 680px;
            margin-bottom: 0;
        }

        .home-hero-glow {
            position: absolute;
            width: 190px;
            height: 190px;
            right: 7%;
            top: 12%;
            border-radius: 50%;
            background: linear-gradient(
                135deg,
                rgba(75,160,255,0.20),
                rgba(151,115,255,0.20)
            );
            filter: blur(2px);
            pointer-events: none;
        }
        </style>

        <div class="home-hero">
            <div class="home-hero-glow"></div>

            <div class="home-hero-tag">
                ✦ YOUR NEXT STEP STARTS HERE
            </div>

            <h1>Discover. Learn. Grow.</h1>

            <p>
                Find internships, hackathons, courses, workshops
                and opportunities that help move your career forward.
            </p>
        </div>
        """
    )

    # ENGLISH-ONLY SMART SEARCH

    st.subheader("🔎 Smart Opportunity Search")

    search_mode = st.radio(
        "Choose Search Mode",
        [
            "Smart Search (English)",
            "Keyword Search",
        ],
        horizontal=True,
    )

    # PREMIUM AI SEARCH BAR

    render_html(
        """
        <div class="premium-search-heading">
            <span>✦ AI POWERED SEARCH</span>
            <h3>What opportunity are you looking for?</h3>
            <p>
                Describe your interests, skills or career goals in natural English.
            </p>
        </div>
        """
    )

    search_query = st.text_input(
        "Search in English",
        placeholder="✦  e.g. I want to learn Python...",
        key="premium_opportunity_search",
        label_visibility="collapsed",
    )

    # SMART SEARCH AUTOCOMPLETE

    suggestion_columns = [
        "opportunity_title",
        "provider_name",
        "domain",
        "required_skills",
    ]

    suggestion_options = []

    for column in suggestion_columns:

        values = (
            df[column]
            .dropna()
            .astype(str)
            .str.strip()
            .tolist()
        )

        suggestion_options.extend(
            value for value in values if value
        )

    suggestion_options = sorted(
        set(suggestion_options),
        key=str.casefold,
    )

    selected_suggestion = st.selectbox(
        "Quick Search Suggestions",
        options=suggestion_options,
        index=None,
        placeholder="Type a title, provider, domain or skill...",
        accept_new_options=True,
        help="Select a suggestion or enter your own search query.",
    )

    if selected_suggestion:
        search_query = selected_suggestion

    if search_mode == "Smart Search (English)":
        st.caption(
            "AI-powered search understands the meaning of your query."
        )
    else:
        st.caption(
            "Keyword search finds exact matching text."
        )

    # CATEGORY FILTER

    selected_category = st.selectbox(
        "Filter by Category",
        ["All Categories"]
        + sorted(
            df["display_category"]
            .dropna()
            .astype(str)
            .unique()
            .tolist()
        ),
        key="explore_category_filter",
    )

    # LOCATION AND MODE FILTERS

    with st.container(
        border=True,
        key="explore_filter_panel",
    ):

        st.markdown("### Refine Your Search")

        filter_col1, filter_col2 = st.columns(2)

        location_options = ["All Locations"] + sorted(
            df["location"]
            .dropna()
            .astype(str)
            .unique()
            .tolist()
        )

        with filter_col1:

            selected_location = st.selectbox(
                "Filter by Location",
                location_options,
            )

        mode_options = ["All Modes"] + sorted(
            df["mode"]
            .dropna()
            .astype(str)
            .unique()
            .tolist()
        )

        with filter_col2:

            selected_mode = st.selectbox(
                "Filter by Mode",
                mode_options,
            )

    # APPLY CATEGORY, LOCATION AND MODE FILTERS

    filtered_df = df.copy()

    if selected_category != "All Categories":
        filtered_df = filtered_df[
            filtered_df["display_category"] == selected_category
        ]

    if selected_location != "All Locations":
        filtered_df = filtered_df[
            filtered_df["location"].astype(str) == selected_location
        ]

    if selected_mode != "All Modes":
        filtered_df = filtered_df[
            filtered_df["mode"].astype(str) == selected_mode
        ]

    # APPLY SELECTED SEARCH MODE

    if search_query.strip():

        if search_mode == "Smart Search (English)":

            with st.spinner(
                "Understanding your query and searching opportunities..."
            ):

                semantic_model = get_semantic_model()

                all_embeddings = get_opportunity_embeddings(
                    df,
                    semantic_model,
                )

                filtered_embeddings = all_embeddings[
                    filtered_df.index.to_numpy()
                ]

                filtered_df = search_opportunities(
                    df=filtered_df,
                    query=search_query,
                    model=semantic_model,
                    opportunity_embeddings=filtered_embeddings,
                    threshold=0.40,
                )

        else:

            search_columns = [
                "opportunity_title",
                "provider_name",
                "domain",
                "required_skills",
            ]

            search_mask = (
                filtered_df[search_columns]
                .fillna("")
                .astype(str)
                .apply(
                    lambda column: column.str.contains(
                        search_query.strip(),
                        case=False,
                        regex=False,
                    )
                )
                .any(axis=1)
            )

            filtered_df = filtered_df[search_mask]

    st.write(
        "Total Matching Listings:",
        len(filtered_df),
    )

    st.divider()

    if filtered_df.empty:

        st.warning(
            "No current listings available in this category."
        )

    else:

        for index, (_, row) in enumerate(filtered_df.iterrows()):

            title = display_value(
                row["opportunity_title"],
                "Untitled Opportunity",
            )

            provider = display_value(
                row["provider_name"]
            )

            with st.container(
                border=True,
                key=f"opportunity_card_{index}",
            ):

                st.subheader(title)

                st.caption(
                    f"Provided by {provider}"
                )

                # SEMANTIC MATCH SCORE

                if (
                    search_query.strip()
                    and search_mode == "Smart Search (English)"
                    and "semantic_score_percent" in filtered_df.columns
                ):

                    match_score = float(
                        row["semantic_score_percent"]
                    )

                    match_score = max(
                        0,
                        min(100, match_score),
                    )

                    st.caption(
                        f"AI Semantic Match: {match_score:.1f}%"
                    )

                    st.progress(int(match_score))

                # OPPORTUNITY INFORMATION

                col1, col2, col3 = st.columns(3)

                with col1:
                    st.markdown("**Location**")
                    st.write(display_value(row["location"]))

                with col2:
                    st.markdown("**Mode**")
                    st.write(display_value(row["mode"]))

                with col3:
                    st.markdown("**Fees**")
                    st.write(display_value(row["ui_fees"]))

                # VERIFICATION STATUS

                st.caption(
                    "Verification: "
                    + display_value(row["ui_verification_label"])
                )

                st.divider()

                # FULL OPPORTUNITY DETAILS

                with st.expander("View Full Details"):

                    st.write(
                        "**Opportunity Type:**",
                        display_value(row["opportunity_type"]),
                    )

                    st.write(
                        "**Listing Type:**",
                        display_value(row["record_granularity"]),
                    )

                    st.write(
                        "**Domain:**",
                        display_value(row["domain"]),
                    )

                    st.write(
                        "**Duration:**",
                        display_value(row["ui_duration"]),
                    )

                    st.write(
                        "**Eligibility:**",
                        display_value(row["ui_eligibility"]),
                    )

                    st.write(
                        "**Required Skills:**",
                        display_value(row["ui_required_skills"]),
                    )

                    st.write(
                        "**Start Date:**",
                        display_value(row["ui_start_date"]),
                    )

                    st.write(
                        "**Deadline:**",
                        display_value(row["ui_deadline"]),
                    )

                    st.write(
                        "**Verification Status:**",
                        display_value(row["ui_verification_label"]),
                    )

                    official_url = display_value(
                        row["official_url"],
                        "",
                    )

                    if (
                        official_url.startswith("https://")
                        or official_url.startswith("http://")
                    ):

                        st.link_button(
                            "Visit Official Website ↗",
                            official_url,
                        )

                    else:

                        st.info(
                            "Official link is not available."
                        )

                    st.caption(
                        "Please confirm current availability, "
                        "fees and eligibility with the provider."
                    )


# --------------------------------------------------
# STUDENT PROFILE PAGE
# --------------------------------------------------

elif page == "Student Profile":

    render_student_profile_page()


# --------------------------------------------------
# INTERVIEW SCREEN
# --------------------------------------------------

elif page == "Interview Screen":

    render_interview_engine()

    st.divider()

    if st.button(
        "⬅ Back to Configuration",
        key="back_to_interview_configuration",
    ):

        st.session_state["interview_started"] = False
        st.rerun()


# --------------------------------------------------
# INTERVIEW PREPARATION PAGE
# --------------------------------------------------

elif page == "Interview Preparation":

    render_interview_preparation_page()


# --------------------------------------------------
# ABOUT PAGE
# --------------------------------------------------

elif page == "About":

    st.title("About NextStep AI")

    st.write(
        "NextStep AI helps students discover relevant "
        "learning and career opportunities."
    )

    st.write(
        "Our goal is to make opportunity discovery easier "
        "through intelligent recommendations."
    )

    st.caption(
        "NextStep AI | Student Opportunity Platform"
    )
