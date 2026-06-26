import os
import sys
import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

# Enable colors on Windows
if os.name == "nt":
    os.system("")


# Terminal colors
class Style:
    HEADER = "\033[95m"
    BLUE = "\033[94m"
    CYAN = "\033[96m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    RED = "\033[91m"
    BOLD = "\033[1m"
    END = "\033[0m"
    BG_CYAN = "\033[46m"


def print_banner():
    """Print the program title."""

    print(f"{Style.CYAN}{Style.BOLD}")
    print(" ┌────────────────────────────────────────────────────────┐")
    print(" │             AI TECH STACK RECOMMENDER SYSTEM           │")
    print(" └────────────────────────────────────────────────────────┘")
    print(f"{Style.END}")


def calculate_cosine_similarity(vec1, vec2):
    """Calculate cosine similarity between two vectors."""

    dot = np.dot(vec1, vec2)
    norm1 = np.linalg.norm(vec1)
    norm2 = np.linalg.norm(vec2)

    if norm1 == 0 or norm2 == 0:
        return 0.0

    return float(dot / (norm1 * norm2))


def load_dataset(filepath):
    """Load the dataset."""

    if not os.path.exists(filepath):
        print(f"{Style.RED}Dataset not found: {filepath}{Style.END}")
        sys.exit(1)

    try:
        df = pd.read_csv(filepath)
        df.columns = [col.strip() for col in df.columns]
        return df

    except Exception as e:
        print(f"{Style.RED}Error: {e}{Style.END}")
        sys.exit(1)


def run_onboarding_survey(available_skills):
    """Ask the user to enter their skills."""

    print(f"\n{Style.BOLD}{Style.BLUE}=== Enter Your Skills ==={Style.END}")
    print("Enter at least 3 skills.")
    print("Example: Python, SQL, Docker, Cloud Computing\n")

    suggestions = sorted(list(available_skills))[:15]

    print(f"{Style.YELLOW}Some common skills:{Style.END}")
    print(", ".join(suggestions))
    print("-" * 60)

    user_skills = []

    while True:

        prompt = f"Skill #{len(user_skills)+1} (or 'done'): "
        skill = input(prompt).strip()

        if skill.lower() == "done":

            if len(user_skills) < 3:
                print("Please enter at least 3 skills.")
                continue

            break

        if not skill:
            print("Skill cannot be empty.")
            continue

        if any(skill.lower() == s.lower() for s in user_skills):
            print("You already entered that skill.")
            continue

        user_skills.append(skill)
        print(f"Added: {skill}")

    print("\nSkills entered:")
    print(", ".join(user_skills))
    print()

    return user_skills


def recommend_careers(user_skills, df):
    """Generate career recommendations."""

    corpus = df["Skills"].tolist()
    user_doc = ", ".join(user_skills)

    vectorizer = TfidfVectorizer(stop_words="english")

    tfidf_matrix = vectorizer.fit_transform(corpus)

    user_vector = vectorizer.transform([user_doc]).toarray()[0]

    feature_names = vectorizer.get_feature_names_out()
    idf_scores = vectorizer.idf_

    idf_dict = dict(zip(feature_names, idf_scores))

    similarities = []
    role_vectors = tfidf_matrix.toarray()

    for i, row in df.iterrows():

        role_vector = role_vectors[i]

        score = calculate_cosine_similarity(
            user_vector,
            role_vector,
        )

        similarities.append(
            (
                row["Role"],
                score,
                row["Skills"],
                row["Description"],
            )
        )

    similarities.sort(
        key=lambda x: x[1],
        reverse=True,
    )

    return similarities, idf_dict, vectorizer

    def main():

    print_banner()

    # Load dataset
    dataset_path = os.path.join(
        os.path.dirname(__file__),
        "raw_skills.csv",
    )

    df = load_dataset(dataset_path)

    # Collect available skills
    all_skills = set()

    for skills in df["Skills"].dropna():
        for skill in skills.split(","):
            all_skills.add(skill.strip().title())

    # Get user skills
    user_skills = run_onboarding_survey(all_skills)

    # Find recommendations
    similarities, idf_dict, vectorizer = recommend_careers(
        user_skills,
        df,
    )

    print(f"{Style.BOLD}{Style.BLUE}")
    print("=== TF-IDF Scores ===")
    print(f"{Style.END}")

    print("TF-IDF values for your skills:\n")

    user_doc = ", ".join(user_skills)
    tokens = vectorizer.build_analyzer()(user_doc)

    print("┌──────────────────────┬───────────┬────────────────────────────────────────────┐")
    print("│ Skill                │ IDF Score │ Note                                       │")
    print("├──────────────────────┼───────────┼────────────────────────────────────────────┤")

    for token in sorted(set(tokens)):

        if token in idf_dict:

            score = idf_dict[token]

            if score < 2.0:
                note = "Common skill"
                color = Style.RED

            elif score < 2.5:
                note = "Moderately common"
                color = Style.YELLOW

            else:
                note = "Specific skill"
                color = Style.GREEN

            print(
                f"│ {token:<20} │ "
                f"{color}{score:9.4f}{Style.END} │ "
                f"{note:<42} │"
            )

        else:

            print(
                f"│ {token:<20} │ "
                f"{Style.RED}{0.0:9.4f}{Style.END} │ "
                f"Not found in dataset{'':<22} │"
            )

    print("└──────────────────────┴───────────┴────────────────────────────────────────────┘")

    print("\nFinding career matches...\n")

    for role, score, _, _ in similarities:

        print(
            f"Checking {role:<25} "
            f"{score:.4f}"
        )

    recommendations = similarities[:3]

    print(f"\n{Style.BOLD}{Style.GREEN}")
    print("Top 3 Career Matches")
    print(f"{Style.END}")

    for index, (role, score, skills, description) in enumerate(
        recommendations,
        start=1,
    ):

        role_skills = [
            s.strip().lower()
            for s in skills.split(",")
        ]

        user_lower = [
            s.lower()
            for s in user_skills
        ]

        matched = [
            s
            for s in user_skills
            if s.lower() in role_skills
        ]

        missing = [
            s.strip().title()
            for s in skills.split(",")
            if s.strip().lower() not in user_lower
            and s.strip().lower()
            not in [
                "software",
                "development",
                "programming",
            ]
        ]

        print("\n" + "=" * 60)

        print(
            f"{index}. {role} "
            f"({score * 100:.1f}% Match)"
        )

        print("-" * 60)

        print(f"Description: {description}")

            # Matching skills
        if matched:
            print("Matching Skills:")
            print(", ".join(matched))
        else:
            print("Matching Skills: None")

        # Skills to learn
        if missing:
            print("\nSkills to Learn:")
            print(", ".join(missing[:5]))

        # Simple recommendation
        role_name = role.lower()

        if "data" in role_name or "scientist" in role_name:
            suggestion = (
                "Practice Python, Pandas, NumPy, and build "
                "a few machine learning projects."
            )

        elif "devops" in role_name or "cloud" in role_name:
            suggestion = (
                "Practice Docker, AWS, and CI/CD by "
                "building a small project."
            )

        elif "frontend" in role_name or "ui" in role_name:
            suggestion = (
                "Build responsive web pages using "
                "HTML, CSS, JavaScript, and React."
            )

        elif "security" in role_name:
            suggestion = (
                "Learn Linux, networking, and practice "
                "using Wireshark and basic security tools."
            )

        else:
            suggestion = (
                "Build a small project and upload it "
                "to GitHub."
            )

        print(f"\nNext Step: {suggestion}")

    print("\n" + "=" * 60)
    print("Thanks for using the Tech Stack Recommender!")
    print("=" * 60)


if __name__ == "__main__":
    main()