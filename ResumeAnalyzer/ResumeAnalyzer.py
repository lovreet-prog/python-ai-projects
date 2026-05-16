print("=== Resume Analyzer ===")

resume_text = input("Paste your resume text:\n").lower()

skills = [
    "python",
    "java",
    "c++",
    "sql",
    "machine learning",
    "data analysis",
    "communication",
    "problem solving"
]
matched_skills = []

for skill in skills:
    if skill in resume_text:
        matched_skills.append(skill)

score = len(matched_skills)

print("\nResume Analysis Result")
print("-----------------------")

if matched_skills:
    print("Skills Found:")
    for skill in matched_skills:
        print("-", skill)
else:
    print("No matching skills found.")

print("\nResume Score:", score, "/", len(skills))

if score >= 6:
    print("Strong profile!")
elif score >= 3:
    print("Moderate profile.")
else:
    print("Needs improvement.")
