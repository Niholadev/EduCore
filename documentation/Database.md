# Database entities

An entity represents something we need to store information about.

Your project brief identifies seven main entities.

|Entity|What it represents|
|---|---|
|User|An account that can authenticate into the system.|
|Student|Additional information about a student.|
|Teacher|Additional information about a teacher.|
|Course|A course offered by the school.|
|Enrolment|A student's registration for a course.|
|Attendance|A student's attendance record.|
|Result|A student's examination or assessment result.|
# Database Relationship
# Preliminary database relationships

Based on the brief, this is our proposed relationship structure.

| Relationship            | Cardinality |
| ----------------------- | ----------- |
| User → Student          | One-to-One  |
| User → Teacher          | One-to-One  |
| Teacher → Course        | One-to-Many |
| Student → Enrolment     | One-to-Many |
| Course → Enrolment      | One-to-Many |
| Enrolment → Attendance  | One-to-Many |
| Enrolment → Result      | One-to-Many |

## **Important database constraints**

Before implementing this in Django, make sure these rules are enforced:

| Table      | Constraint                                                                     |
| ---------- | ------------------------------------------------------------------------------ |
| User       | Username and email unique                                                      |
| Student    | `user_id` unique                                                               |
| Teacher    | `user_id` unique                                                               |
| Course     | `course_code` unique                                                           |
| Enrolment  | Unique (`student_id`, `course_id`)                                             |
| Attendance | Unique (`enrolment_id`, `attendance_date`) if there's only one session per day |
