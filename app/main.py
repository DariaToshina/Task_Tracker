from fastapi import FastAPI, Form, Depends, Cookie, Request
from fastapi.responses import RedirectResponse, HTMLResponse
from .database import init_db, get_db
from .auth import register_user, authenticate_user, create_token, get_current_user
from sqlalchemy.ext.asyncio import AsyncSession

from .api import router as client_router

app = FastAPI()
app.include_router(client_router)

@app.on_event("startup")
async def startup():
    await init_db()

@app.get("/", response_class=HTMLResponse)
async def home():
    return "<p>Добро пожаловать в Task Tracker!</p><p><a href='/register'>Регистрация</a> | <a href='/login'>Вход</a></p>"

@app.get("/register", response_class=HTMLResponse)
async def register_form():
    return """
        <form method="post" action="/register">
            <input name="email" placeholder="Email"><br>
            <input name="password" type="password" placeholder="Пароль"><br>
            <button type="submit">Зарегистрироваться</button>
        </form>"""

@app.post("/register")
async def register(email: str = Form(...), password: str = Form(...), db: AsyncSession = Depends(get_db)):
    await register_user(email, password, db)
    return RedirectResponse(url="/login", status_code=303)

@app.get("/login", response_class=HTMLResponse)
async def login_form():
    return """
        <form method="post" action="/login">
            <input name="email" placeholder="Email"><br>
            <input name="password" type="password" placeholder="Пароль"><br>
            <button type="submit">Войти</button>
        </form>"""

@app.post("/login")
async def login(email: str = Form(...), password: str = Form(...), db: AsyncSession = Depends(get_db)):
    user = await authenticate_user(email, password, db)
    if not user:
        return HTMLResponse("<p>Неверные данные. <a href='/login'>Попробовать снова</a></p>")
    token = create_token(user.email)
    response = RedirectResponse(url="/me", status_code=303)
    response.set_cookie(key="access_token", value=token, httponly=True)
    return response

@app.get("/me")
async def me(request: Request, access_token: str = Cookie(None), db: AsyncSession = Depends(get_db)):
    if not access_token:
        return RedirectResponse(url="/login")
    user = await get_current_user(access_token, db)
    if not user:
        return RedirectResponse(url="/login")
    return HTMLResponse(f"<p>Вы вошли как: {user.email}</p><a href='/logout'>Выйти</a>")

@app.get("/logout")
async def logout():
    response = RedirectResponse(url="/", status_code=303)
    response.delete_cookie("access_token")
    return response
