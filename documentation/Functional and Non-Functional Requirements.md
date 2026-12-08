Functional requirements describe what the system must actually do.

We'll divide them into seven modules.

| Module             | Required functionality                                      |     |
| ------------------ | ----------------------------------------------------------- | --- |
| User Management    | Registration, login, JWT authentication, roles and profiles |     |
| Student Management | Student CRUD operations                                     |     |
| Teacher Management | Teacher creation, viewing and updating                      |     |
| Course Management  | Course CRUD and teacher assignment                          |     |
| Enrolment          | Enrol students into courses                                 |     |
| Attendance         | Record and retrieve attendance                              |     |
| Results            | Record and retrieve examination results                     |     |
|                    |                                                             |     |
Let's examine an example.

**Enrolment module**

Suppose:

- Student: Eniola.
- Course: Python Programming.

The administrator enrols Eniola in Python Programming.

The system must:

1. Confirm that Eniola exists.
2. Confirm that the course exists.
3. Check whether Eniola is already enrolled.
4. Create the enrolment.
5. Save the relationship in the database.

If Eniola is already enrolled, the system must reject the duplicate enrolment.

This is a business rule, not just a database operation.



### Non-functional requirements

These describe how the system should operate.

| Requirement     | Meaning                                                 |     |
| --------------- | ------------------------------------------------------- | --- |
| Security        | Protect user accounts and private academic information. |     |
| Performance     | Retrieve records efficiently.                           |     |
| Reliability     | Store information correctly and consistently.           |     |
| Maintainability | Organise code so it can be updated easily.              |     |
| Scalability     | Structure the application to accommodate future growth. |     |
| Usability       | Provide clear API responses and error messages.         |     |

Your instructor also explicitly requires:

- Middleware and request logging.
- Search and filtering.
- Pagination.
- Caching.
- Automated testing.

These are part of our implementation requirements.