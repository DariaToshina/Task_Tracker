# Task Tracker (Python)

1 level Python session-based Task Tracker

### Requirements
- fastapi
- uvicorn
- python-multipart
- Any browser

### Installation
1. Clone the repository or download the zip archive.
2. Create and activate a virtual environment
3. Install dependencies
4. Start the server


### Api endpoints
GET  /                 Home page
POST /register         Registration form
POST /register         Registration
GET  /login            Login form
POST /login            Login
GET  /me               Personal account
GET  /logout           Deletes cookies and redirects to /

### General structure of the project
fastapi-auth-app/
│
├── app/
│   ├── __init__.py
│   └── main.py
│
├── requirements.txt
└── README.md