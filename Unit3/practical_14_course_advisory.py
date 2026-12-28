"""Practical 14: Recommend elective courses using interests and skills."""

COURSES = {
    "Artificial Intelligence": {"interests": {"AI", "problem solving"}, "skills": {"python", "math"}},
    "Web Development": {"interests": {"web", "design"}, "skills": {"html", "css", "javascript"}},
    "Cyber Security": {"interests": {"security", "networking"}, "skills": {"networking", "python"}},
    "Data Science": {"interests": {"data", "AI"}, "skills": {"python", "math", "sql"}},
    "Cloud Computing": {"interests": {"cloud", "technology"}, "skills": {"networking", "linux"}},
}


def recommend_courses(interests, skills):
    scores = {}
    for course, details in COURSES.items():
        score = len(interests & details["interests"]) + len(skills & details["skills"])
        scores[course] = score
    return sorted(scores.items(), key=lambda item: item[1], reverse=True)


def main():
    print("UNIVERSITY COURSE ADVISORY SYSTEM")
    interests = set(input("Enter interests (comma-separated, e.g. AI, web): ").lower().replace(" ", "").split(","))
    skills = set(input("Enter skills (comma-separated, e.g. python, html): ").lower().replace(" ", "").split(","))
    results = recommend_courses(interests, skills)
    print("\nRecommended electives:")
    for course, score in results:
        if score > 0:
            print(f"- {course} (match score: {score})")
    if not any(score > 0 for _, score in results):
        print("No strong match found. Explore the available courses and their prerequisites.")


if __name__ == "__main__":
    main()
