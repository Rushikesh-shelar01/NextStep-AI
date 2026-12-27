import re

import numpy as np
import re
import pandas as pd
from sentence_transformers import SentenceTransformer


MODEL_NAME = "paraphrase-multilingual-MiniLM-L12-v2"
DEFAULT_THRESHOLD = 0.40

SEARCH_COLUMNS = [
    "opportunity_title",
    "provider_name",
    "domain",
    "required_skills"
]


def build_search_text(df):
    """Prepare searchable text from opportunity records."""

    available_columns = [
        col for col in SEARCH_COLUMNS
        if col in df.columns
    ]

    if not available_columns:
        raise ValueError("No valid search columns found.")

    return (
        df[available_columns]
        .fillna("")
        .astype(str)
        .agg(" ".join, axis=1)
        .tolist()
    )


def load_semantic_model():
    """Load the multilingual model locally."""

    return SentenceTransformer(
        MODEL_NAME,
        device="cpu"
    )


def encode_opportunities(df, model):
    """Generate normalized embeddings for opportunities."""

    texts = build_search_text(df)

    embeddings = model.encode(
        texts,
        convert_to_numpy=True,
        normalize_embeddings=True,
        show_progress_bar=False
    )

    return embeddings


def search_opportunities(
    df,
    query,
    model,
    opportunity_embeddings,
    threshold=DEFAULT_THRESHOLD
):
    """Find opportunities using multilingual semantic similarity."""

    if not query or not query.strip():
        return df.copy()

    if len(df) == 0:
        return df.copy()

    expanded_query = expand_technology_query(query)

    query_embedding = model.encode(
        expanded_query,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    scores = np.dot(
        opportunity_embeddings,
        query_embedding
    )

    results = df.copy()

    results["semantic_score"] = scores
    results["semantic_score_percent"] = (
        results["semantic_score"] * 100
    ).round(2)

    results = results[
        results["semantic_score"] >= threshold
    ]

    return results.sort_values(
        by="semantic_score",
        ascending=False
    )


print("NextStep AI Semantic Search Module Created.")


# ---------------------------------------------------------

# ---------------------------------------------------------

# ---------------------------------------------------------
# TECHNOLOGY SYNONYM MAPPING - ENGLISH ONLY
# ---------------------------------------------------------

TECHNOLOGY_ALIASES = {'artificial intelligence': ['artificial intelligence', 'machine intelligence', 'ai'], 'machine learning': ['ml', 'machine learning', 'machine learning algorithms'], 'generative ai': ['gen ai', 'genai', 'generative ai', 'llm', 'large language model', 'large language models', 'prompt engineering', 'rag', 'retrieval augmented generation'], 'deep learning': ['deep learning', 'neural networks', 'cnn', 'rnn'], 'python programming': ['python', 'python programming', 'python coding'], 'java programming': ['java', 'core java', 'advanced java', 'java programming'], 'c programming': ['c language', 'c programming'], 'c++ programming': ['c++', 'cpp', 'c plus plus'], 'dotnet development': ['.net', 'dotnet', 'asp.net', 'c#'], 'data science': ['data science', 'data scientist'], 'data analytics': ['data analytics', 'data analysis', 'analytics', 'data analyst', 'business analytics'], 'data engineering': ['data engineering', 'data engineer', 'etl', 'pyspark', 'databricks', 'airflow', 'kafka'], 'sql database': ['sql', 'mysql', 'oracle sql', 'database', 'mongodb', 'oracle', 'postgresql'], 'power bi': ['power bi', 'powerbi', 'business intelligence'], 'web development': ['web development', 'web dev', 'frontend', 'front end', 'backend', 'back end', 'full stack', 'html', 'css', 'javascript', 'php'], 'react development': ['react', 'reactjs', 'react.js'], 'angular development': ['angular', 'angularjs'], 'node development': ['node', 'nodejs', 'node.js'], 'cybersecurity': ['cybersecurity', 'cyber security', 'ethical hacking', 'hacking', 'penetration testing', 'pentesting', 'kali linux', 'digital forensics', 'soc', 'vulnerability assessment', 'ceh'], 'cloud computing': ['cloud', 'cloud computing'], 'devops': ['devops', 'ci cd', 'cicd', 'docker', 'kubernetes'], 'networking': ['networking', 'computer networks', 'ccna', 'routing', 'switching', 'cisco'], 'linux operating systems': ['linux', 'ubuntu', 'operating systems'], 'software testing': ['software testing', 'manual testing', 'automation testing', 'qa', 'quality assurance'], 'android development': ['android', 'android development', 'mobile app development'], 'software development': ['software development', 'software engineering'], 'cad cam cae': ['cad', 'cam', 'cae', 'autocad', 'solidworks'], '3d printing': ['3d printing', '3d scanning', 'additive manufacturing'], 'digital marketing': ['digital marketing', 'seo', 'social media marketing'], 'hackathon': ['hackathon', 'coding competition', 'innovation challenge'], 'aws cloud': ['AWS', 'Amazon Web Services', 'cloud computing', 'EC2', 'S3', 'Lambda', 'IAM', 'AWS deployment']}

PROVIDER_ALIASES = {'AWS Cloud': ['aws', 'amazon web services'], 'Azure Cloud': ['azure', 'microsoft azure'], 'Google Cloud': ['gcp', 'google cloud']}


def contains_any_term(text, terms):
    """Check aliases using whole-word matching."""

    text = str(text).lower()

    for term in sorted(terms, key=len, reverse=True):

        pattern = (
            r"(?<!\w)" +
            re.escape(term.lower()) +
            r"(?!\w)"
        )

        if re.search(pattern, text):
            return True

    return False


def detect_search_query(query):
    """Detect technology categories and specific cloud providers."""

    if not isinstance(query, str) or not query.strip():
        return []

    detected = []
    query_lower = query.lower()

    # Detect specific cloud providers first.
    for provider, aliases in PROVIDER_ALIASES.items():

        if contains_any_term(query_lower, aliases):
            detected.append(provider.lower())

    # Detect technology categories.
    for category, aliases in TECHNOLOGY_ALIASES.items():

        if category == "cloud computing" and detected:
            continue

        if category == "software testing":
            if contains_any_term(
                query_lower,
                ["penetration testing", "pentesting"]
            ):
                continue

        if contains_any_term(query_lower, aliases):
            detected.append(category)

    # Avoid duplicate AI classification for GenAI queries.
    if "generative ai" in detected:
        detected = [
            item for item in detected
            if item != "artificial intelligence"
        ]

    return list(dict.fromkeys(detected))


def expand_technology_query(query):
    """Expand technology queries while preserving existing API."""

    if not isinstance(query, str) or not query.strip():
        return query

    detected_categories = detect_search_query(query)

    expanded_terms = [query.strip()]

    provider_lookup = {
        provider.lower(): aliases
        for provider, aliases in PROVIDER_ALIASES.items()
    }

    for category in detected_categories:

        expanded_terms.append(category)

        if category in provider_lookup:
            expanded_terms.extend(provider_lookup[category])

        elif category in TECHNOLOGY_ALIASES:
            expanded_terms.extend(TECHNOLOGY_ALIASES[category])

    return " ".join(dict.fromkeys(expanded_terms))
