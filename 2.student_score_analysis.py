import requests
import matplotlib.pyplot as plt
from statistics import mean

# Fetch student data from api 
url = input("Enter student API URL: ").strip()
response = requests.get(url, timeout=15)
response.raise_for_status()
students = response.json()

#check for if data is not present in api
if not students:
    raise ValueError("The API returned no student records.")

#dictonary for names and scores
names = [student["name"] for student in students]
scores = [float(student["score"]) for student in students]

# Calculate mean and print average 
average = mean(scores)
print(f"Average score: {average:.2f}")

#create bar chart
plt.figure(figsize=(9, 5))
plt.bar(names, scores, label="Student scores")
plt.axhline(
    average,
    linestyle="--",
    label=f"Average: {average:.2f}"
)
plt.xlabel("Student")
plt.ylabel("Score")
plt.title("Student Test Score Analysis")
plt.legend()
plt.tight_layout()
plt.savefig("student_scores.png")
plt.show()