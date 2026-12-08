# Initial business rules

These are rules the application must enforce.

|No.|Business rule|
|---|---|
|1|Every protected endpoint requires authentication.|
|2|Every user must have an assigned role.|
|3|Students cannot access another student's private academic records.|
|4|Teachers can manage attendance and results only for their assigned courses.|
|5|A student cannot enrol in the same course twice.|
|6|Course codes must be unique.|
|7|Attendance must be Present, Absent or Late.|
|8|Examination scores must fall within the defined range.|
|9|Passwords must never be stored as plain text.|
|10|Only authorised administrators can create or delete courses.|

For examination scores, I propose a range of **0–100**, unless your instructor specifies otherwise.