⚡ Movies REST API

A Python-based REST API project built with FastAPI, featuring database population through an external API and custom API endpoints for accessing stored movie information.

✨ Features

- External API Integration: Retrieve movie information from an external API.
- Database Population: Collect and store movie data in a local database.
- REST API Development: Build custom API endpoints using FastAPI.
- Data Retrieval: Access stored movie information through API requests.
- API Testing: Test endpoints and retrieve data to verify API functionality.

🛠️ Technologies Used

- Python
- FastAPI
- SQLite
- REST API
- Uvicorn

🔄 How It Works

1. Movie information is retrieved from an external API.
2. The collected data is stored in a local database.
3. FastAPI is used to develop a custom REST API.
4. API endpoints provide access to the stored movie data.
5. Endpoints are tested to verify that data can be retrieved successfully.

⚙️ Installation

1. Clone the repository:

git clone YOUR_REPOSITORY_URL

2. Navigate to the project directory:

cd Movies-API

3. Install dependencies:

pip install -r requirements.txt

▶️ Run the Application

python -m uvicorn src.fasap:api --reload

📚 API Documentation

After starting the application, visit the following address to explore and test the API endpoints using Swagger UI:

http://127.0.0.1:8000/docs

🎯 Project Purpose

This project was developed to gain practical experience in API integration, database management, RESTful API development, and backend development using FastAPI.

---

⭐ Thanks for checking out this project!