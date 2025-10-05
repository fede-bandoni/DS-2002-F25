import csv
import json
import pandas as pd

#Task 1
data = [
    [101, "Computer Engineering", 3.5, "No", "15.0"],
    [102, "Electrical Engineering", 3, "No", "12.5"],
    [103, "Computer Science", 3.9, "Yes", "18.0"],
    [104, "Mechanical Engineering", 2, "No", "10.5"],
    [105, "Data Science", 3.2, "Yes", "16.5"]
]

headers = ["student_id", "major", "GPA", "is_cs_major", "credits_taken"]


with open("raw_survey_data.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(headers)  # Write header row
    writer.writerows(data)    # Write all student rows

print("raw_survey_data.csv created successfully!")

#task 2
courses = [
    {
        "course_id": "ECE2600",
        "section": "001",
        "title": "Electronics",
        "level": 2000,
        "instructors": [
            {"name": "Prof. Zhang", "role": "Primary"},
            {"name": "Same Holliday", "role": "TA"}
        ]
    },
    {
        "course_id": "DS2002",
        "section": "001",
        "title": "Data Science Systems",
        "level": 2000,
        "instructors": [
	    {"name": "Austin Rivera", "role": "Primary"},
            {"name": "Heywood Williams-Tracy", "role": "TA"}
        ]
    },
    {
        "course_id": "CS3130",
        "section": "001",
        "title": "Computer Systems and Org 2",
        "level": 3000,
        "instructors": [
            {"name": "Prof. Reiss", "role": "Primary"}
        ]
    },
    {
        "course_id": "CS3140",
        "section": "002",
        "title": "Software Dev Essentials",
        "level": 3000,
        "instructors": [
            {"name": "Prof. Nguyen", "role": "Primary"}
        ]
    },
    {
        "course_id": "ECE2700",
        "section": "001",
        "title": "Signals and Systems",
        "level": 2000,
        "instructors": [
            {"name": "Dr. Lee", "role": "Primary"}
        ]
    },
    {
        "course_id": "MUBD2630",
        "section": "001",
        "title": "Marching Band III",
        "level": 2000,
        "instructors": [
            {"name": "Dr. Tackitt", "role": "Primary"}
        ]
    },
    {
        "course_id": "ENGR1010",
        "section": "015",
        "title": "Engineering Foundations",
        "level": 1000,
        "instructors": [
            {"name": "Prof. McAlister", "role": "Primary"},
	    {"name": "Fede Bandoni", "role": "TA"}
        ]
    }
]

# Write the data to a JSON file
with open("raw_course_catalog.json", "w") as f:
    json.dump(courses, f, indent=4)

print("raw_course_catalog.json created successfully!")

#task 3
df = pd.read_csv("raw_survey_data.csv")

print("Before cleaning:")
print(df.dtypes)
print(df)

df["is_cs_major"] = df["is_cs_major"].replace({"Yes": True, "No": False})

df = df.astype({
    "GPA": "float64",
    "credits_taken": "float64"
})

df.to_csv("clean_survey_data.csv", index=False)

print("\nAfter cleaning:")
print(df.dtypes)
print(df)
print("\n clean_survey_data.csv created successfully!")

#task 4
with open("raw_course_catalog.json", "r") as f:
    data = json.load(f)

df_courses = pd.json_normalize(
    data,
    record_path=["instructors"],        # expands the instructors list
    meta=["course_id", "title", "level"] # keeps these columns from the parent
)

df_courses.to_csv("clean_course_catalog.csv", index=False)

print("\n clean_course_catalog.csv created successfully!")
print(df_courses)

