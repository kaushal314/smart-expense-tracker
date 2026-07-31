# AI_NOTES.md

# AI Usage Notes

## 1. AI-generated assistance

I used ChatGPT as a development assistant during this assignment. AI was primarily used to:

- Suggest the overall FastAPI project structure.
- Generate the initial versions of the Pydantic schemas and dataclass model.
- Provide examples for the service layer and JSON file storage.
- Help with FastAPI route definitions.
- Suggest pytest test cases.
- Help draft the README file.

## 2. What I reviewed, tested, or changed

I reviewed all AI-generated code before using it and made changes where needed.

Specifically, I:

- Verified that every endpoint behaved as expected using FastAPI Swagger UI and pytest.
- Adjusted the project structure to match the assignment requirements.
- Ensured expenses were stored in a local JSON file instead of using a database.
- Fixed import paths and minor syntax issues.
- Reviewed the business logic for adding, deleting, filtering, and summarizing expenses.
- Confirmed that the API responses matched the required format.

## 3. AI suggestions I chose not to use

AI suggested using a database (SQLite/SQLAlchemy) for persistence.

I decided not to use that approach because the assignment explicitly states that in-memory storage or a local JSON file is sufficient. Using a JSON file kept the project simpler and aligned with the requirements.

AI also suggested adding extra features beyond the assignment scope. I chose to keep the implementation focused on the required functionality.