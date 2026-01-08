

# **GitHub Repository Service**

## **Overview**

This project is a **Python Backend REST API** built with **FastAPI** and **PostgreSQL**.
It allows users to **create, read, update, and delete GitHub repositories** in a local database while fetching repository data from the GitHub API.

The project demonstrates:

* Async data handling with **SQLAlchemy**
* External API integration (**GitHub**)
* Strict validation using **Pydantic**
* Unit & integration testing with **pytest**
* Proper error handling and status codes

---

## **Problem Understanding & Assumptions**

**Interpretation:**
The goal is to build a robust backend that bridges a database and an external API with strict validation and testing.

**Use Case:**
“**GitHub Repository Tracker**” — track repositories, store them in a local database, and keep information like stars, forks, owner, and URL up-to-date.

**Assumptions:**

* No user authentication is required.
* GitHub API is available and rate limits are manageable.
* Repository `owner` and `name` are mandatory fields for creation.
* If a repository already exists in the DB, creation returns `409 Conflict`.
* `stars` and `forks` are integers; `language` can be `null`.

---

## **Design Decisions**

**Database Schema:**

* Table: `repositories`

  | Column   | Type   | Notes                |
  | -------- | ------ | -------------------- |
  | id       | UUID   | Primary key          |
  | name     | string | Repo name            |
  | owner    | string | Repo owner username  |
  | stars    | int    | Number of stars      |
  | forks    | int    | Number of forks      |
  | language | string | Programming language |
  | url      | string | GitHub repo URL      |

* Index on `id` (primary key) for fast lookups

**Project Structure:**

```
app/
  main.py              # FastAPI app
  api/
    repositories.py    # CRUD endpoints
  models/
    repository.py      # SQLAlchemy model
  crud/
    repository.py      # DB CRUD operations
  schemas/
    repository.py      # Pydantic models
  core/
    database.py        # DB connection & session
tests/
  test_repositories.py  # Pytest endpoints
.env.example            # Environment variables
README.md
requirements.txt
```

**Validation Logic:**

* Pydantic models for request/response
* UUID validation for repo IDs
* External API data validation before saving

**External API Design:**

* GitHub API for repository details
* Handled HTTP status codes
* Async requests with `httpx`
* Simple retry/timeout logic can be added if needed

---

## **Solution Approach**

1. **POST `/repositories/`**

   * Receive `owner` and `repo`
   * Fetch repository details from GitHub API
   * Save repo in local DB
   * Return `201 Created` or `409 Conflict` if already exists

2. **GET `/repositories/`**

   * Return all repositories from the database

3. **GET `/repositories/{repo_id}`**

   * Return a single repository by ID
   * Return `404 Not Found` if missing

4. **PUT `/repositories/{repo_id}`**

   * Update `stars` and `forks` for a repo
   * Return updated record or `404 Not Found`

5. **DELETE `/repositories/{repo_id}`**

   * Delete repo by ID
   * Return `204 No Content`

---

## **Error Handling Strategy**

* **404 Not Found:** Repository not found
* **409 Conflict:** Repo already exists
* **422 Unprocessable Entity:** Invalid input
* **500 Internal Server Error:** DB or external API failure
* **FastAPI exception handlers** used globally for consistent responses

---

## **How to Run the Project**

1. **Clone Repo & Enter Directory**

```bash
git clone <your-repo-link>
cd github-repo-service
```

2. **Create Virtual Environment & Activate**

```bash
python -m venv venv
.\venv\Scripts\activate
```

3. **Install Dependencies**

```bash
pip install -r requirements.txt
```

4. **Setup Environment Variables**

* Copy `.env.example` to `.env` and fill in:

```env
DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/dbname
```

5. **Run FastAPI Server**

```bash
uvicorn app.main:app --reload
```

6. **API Docs**

* Open Swagger UI: `http://127.0.0.1:8000/docs`

---

## **Example API Calls**

**Create Repository**

```bash
curl -X POST "http://127.0.0.1:8000/repositories/" -H "Content-Type: application/json" -d '{
  "owner": "octocat",
  "repo": "Hello-World"
}'
```

**Get All Repositories**

```bash
curl http://127.0.0.1:8000/repositories/
```

**Update Repository**

```bash
curl -X PUT "http://127.0.0.1:8000/repositories/<repo_id>" -H "Content-Type: application/json" -d '{
  "stars": 5000,
  "forks": 1200
}'
```

**Delete Repository**

```bash
curl -X DELETE "http://127.0.0.1:8000/repositories/<repo_id>"
```

---

## **Testing**

* Run all tests:

```bash
pytest -v
```

* **Unit Tests:** CRUD logic in `app/crud/repository.py`
* **Integration Tests:** Endpoints in `tests/test_repositories.py`
* **External API calls are mocked** for predictable results

"# github-repo-service" 
