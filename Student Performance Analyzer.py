import csv

scores = {}

with open('students_scores.csv', mode= 'r') as file:
    reader = csv.DictReader(file)
    for row in reader:
        name = row["Name"]
        scores[name] = [
        int(row["Test1"]),
        int(row["Test2"]),
        int(row["Test3"])
        ]       

        
# Helper function for averages
def average(marks):
    return sum(marks) / len(marks)

# Average by student name
def average_score(name):
    if name in scores:
        avg = average(scores[name])
        return f"{name}'s average score is {avg:.2f}" #:.2f ---> 2 shows the answer in 2 decimal places
    else:
        return f"No scores found for {name}"

# Max score
def max_score(name):
    if name in scores:
        max_score = max(scores[name])
        return f"{name}'s highest score is {max_score}"
    else:
        return f"No scores found for {name}"

# Min score
def min_score(name):
    if name in scores:
        min_score = min(scores[name])
        return f"{name}'s lowest score is {min_score}"
    else:
        return f"No scores found for {name}"

# Example usage
print(average_score("John"))
print(max_score("Tim"))
print(min_score("Charlie"))

# Loop through all students and print average
for student, marks in scores.items():
    avg = average(marks) 
    print(f"{student}'s average score is {avg:.2f}")

# Class average
all_scores = []
for marks in scores.values():
    all_scores.extend(marks)

class_avg = average(all_scores)
print(f"Class Average: {class_avg:.2f}") 
