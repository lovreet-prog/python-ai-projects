print("=== Spam Email Classifier ===")
email = input("Enter email message:\n").lower()
spam_keywords = [
    "win",
    "free",
    "money",
    "click",
    "offer",
    "urgent",
    "prize",
    "lottery"
]
spam_score = 0
for word in spam_keywords:
    if word in email:
        spam_score += 1

print("\nAnalysis Result")
print("----------------")

if spam_score >= 2:
    print("Spam Email Detected")
else:
    print("Not Spam")

print("Spam Score:", spam_score)
