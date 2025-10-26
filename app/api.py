from fastapi import APIRouter
from fastapi.responses import HTMLResponse

router = APIRouter()

@router.get("/client", response_class=HTMLResponse)
async def client_page():
    html_content = """
    <!DOCTYPE html>
    <html lang="ru">
    <head>
        <meta charset="UTF-8">
        <title>Task Tracker Client</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                max-width: 500px;
                margin: 40px auto;
                padding: 20px;
                border-radius: 10px;
                background: #f5f5f5;
                box-shadow: 0 0 10px rgba(0,0,0,0.1);
            }
            input, button {
                width: 100%;
                margin: 8px 0;
                padding: 10px;
                font-size: 16px;
            }
            button {
                cursor: pointer;
                background: #4CAF50;
                color: white;
                border: none;
                border-radius: 5px;
            }
            button:hover {
                background: #45a049;
            }
            #result {
                background: white;
                padding: 10px;
                margin-top: 15px;
                border-radius: 5px;
                min-height: 50px;
                border: 1px solid #ddd;
            }
        </style>
    </head>
    <body>
        <h2>🔐 Вход в Task Tracker</h2>
        <input id="email" type="email" placeholder="Email" required>
        <input id="password" type="password" placeholder="Пароль" required>
        <button onclick="login()">Войти</button>
        <button onclick="getMe()">Мой профиль</button>
        <button onclick="logout()">Выйти</button>

        <pre id="result">Результат появится здесь...</pre>

        <script>
            async function login() {
                const email = document.getElementById("email").value;
                const password = document.getElementById("password").value;

                const formData = new FormData();
                formData.append("email", email);
                formData.append("password", password);

                const response = await fetch("/login", {
                    method: "POST",
                    body: formData,
                    credentials: "include"
                });

                document.getElementById("result").textContent =
                    "Ответ сервера: " + response.status + " " + response.statusText;
            }

            async function getMe() {
                const response = await fetch("/me", {
                    method: "GET",
                    credentials: "include"
                });

                if (response.ok) {
                    const text = await response.text();
                    document.getElementById("result").innerHTML = text;
                } else {
                    document.getElementById("result").textContent =
                        "Ошибка: " + response.status + " " + response.statusText;
                }
            }

            async function logout() {
                const response = await fetch("/logout", {
                    method: "GET",
                    credentials: "include"
                });

                document.getElementById("result").textContent = "Вы вышли из системы.";
            }
        </script>
    </body>
    </html>
    """
    return HTMLResponse(content=html_content)


#
# class LoginIn(BaseModel):
#     email: str
#     password: str
#
#
# @router.post("/login")
# async def api_login(data: LoginIn, db: AsyncSession = Depends(get_db)):
#     user = await authenticate_user(data.email, data.password, db)
#     if not user:
#         return JSONResponse({"detail": "Invalid credentials"}, status_code=401)
#     token = create_token(user.email)
#     return {"access_token": token, "token_type": "bearer"}
#
#
# @router.get("/me")
# async def api_me(authorization: str = Header(None), db: AsyncSession = Depends(get_db)):
#     if not authorization or not authorization.startswith("Bearer "):
#         return JSONResponse({"detail": "Missing token"}, status_code=401)
#     token = authorization.split(" ", 1)[1]
#     user = await get_current_user(token, db)
#     if not user:
#         return JSONResponse({"detail": "Invalid token"}, status_code=401)
#     return {"id": user.id, "email": user.email}
