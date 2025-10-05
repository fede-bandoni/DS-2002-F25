# Survey Data Schema

| Column Name | Required Data Type | Brief Description |
| :--- | :--- | :--- |
| `student_id` | `INT` | Unique identifier for each student record. |
| `major` | `VARCHAR(50)` | Student's declared major or field of study. |
| `GPA` | `FLOAT` | Student's grade point average on a 4.0 scale. |
| `is_cs_major` | `BOOL` | Indicates whether the student is a Computer Science major (`True` or `False`). |
| `credits_taken` | `FLOAT` | Total number of course credits the student has completed. |
