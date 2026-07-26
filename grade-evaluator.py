import csv
import sys
import os

def load_csv_data():
    """
    Prompts the user for a filename, checks if it exists, 
    and extracts all fields into a list of dictionaries.
    """
    filename = input("Enter the name of the CSV file to process (e.g., grades.csv): ")
    
    if not os.path.exists(filename):
        print(f"Error: The file '{filename}' was not found.")
        sys.exit(1)
        
    assignments = []
    
    try:
        with open(filename, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                # Convert numeric fields to floats for calculations
                assignments.append({
                    'assignment': row['assignment'],
                    'group': row['group'],
                    'score': float(row['score']),
                    'weight': float(row['weight'])
                })
        return assignments
    except Exception as e:
        print(f"An error occurred while reading the file: {e}")
        sys.exit(1)

def evaluate_grades(data):
    """
    Implement your logic here.
    'data' is a list of dictionaries containing the assignment records.
    """
    print("\n--- Processing Grades ---")

    if not data:
        print("The CSV file is empty. No grades to process.")
        return

    

    # a) Check if all scores are percentage based (0-100)
    for assignment in data:
        if assignment["score"] < 0 or assignment["score"] > 100:
            print(f"Invalid score found in {assignment['assignment']}: {assignment['score']}")
            return

    print("✓ All scores are valid.")

    # b) Validate assignment weights
    total_weight = 0
    formative_weight = 0
    summative_weight = 0

    for assignment in data:
        total_weight += assignment["weight"]

        if assignment["group"].lower() == "formative":
            formative_weight += assignment["weight"]
        elif assignment["group"].lower() == "summative":
            summative_weight += assignment["weight"]

    if abs(total_weight - 100) > 0.001:
        print(f"Error: Total weight is {total_weight}. It should be 100.")
        return

    if abs(formative_weight - 60) > 0.001:
        print(f"Error: Formative weight is {formative_weight}. It should be 60.")
        return

    if abs(summative_weight - 40) > 0.001:
        print(f"Error: Summative weight is {summative_weight}. It should be 40.")
        return

    print("✓ All weights are valid.")

    # c) Calculate Final Grade and GPA
    total_grade = 0
    formative_score = 0
    summative_score = 0

    for assignment in data:
        weighted_mark = (assignment["score"] * assignment["weight"]) / 100
        total_grade += weighted_mark

        if assignment["group"].lower() == "formative":
            formative_score += weighted_mark
        elif assignment["group"].lower() == "summative":
            summative_score += weighted_mark

    gpa = (total_grade / 100) * 5.0

    print(f"Final Grade: {total_grade:.2f}%")
    print(f"Formative Score: {formative_score:.2f}/60")
    print(f"Summative Score: {summative_score:.2f}/40")
    print(f"GPA: {gpa:.2f}")

    # d) Determine Pass/Fail status
    if formative_score >= 30 and summative_score >= 20:
        status = "PASSED"
    else:
        status = "FAILED"

    print(f"Final Status: {status}")

    # e) Determine resubmission options
    failed_formative = []

    for assignment in data:
        if (
            assignment["group"].lower() == "formative"
            and assignment["score"] < 50
        ):
            failed_formative.append(assignment)

    if failed_formative:
        # Find the highest weight among failed formative assignments
        highest_weight = failed_formative[0]["weight"]

        for assignment in failed_formative:
            if assignment["weight"] > highest_weight:
                highest_weight = assignment["weight"]

        print("\nEligible for Resubmission:")

        for assignment in failed_formative:
            if assignment["weight"] == highest_weight:
                print(
                    f"- {assignment['assignment']} "
                    f"(Weight: {assignment['weight']}%, Score: {assignment['score']}%)"
                )
    else:
        print("\nNo formative resubmission required.")

if __name__ == "__main__":
    # 1. Load the data
    course_data = load_csv_data()
    
    # 2. Process the features
    evaluate_grades(course_data)