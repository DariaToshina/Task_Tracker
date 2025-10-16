from fastapi import FastAPI, Form, HTTPException, Header, Cookie
from fastapi.responses import HTMLResponse, RedirectResponse
from uuid import uuid4

app = FastAPI()

users = {}
sessions = {}

@app.get("/", response_class=HTMLResponse)
def index():
    return "<p>Hello, FastAPI is working!!</p> <a href='/register'>Register</a></p></p>"

@app.get("/register", response_class=HTMLResponse)
def register_form():
    return """<form method="post" action="/register">
                <input name="email" placeholder="Email"><br>
                <input name="password" type="password" placeholder="Password"><br>
                <button type="submit">Register</button></form>"""


@app.post("/register")
def register(email: str = Form(...), password: str = Form(...)):
    if email in users:
        raise HTTPException(status_code=400, detail="User already exists")
    users[email] = password
    return RedirectResponse(url="/login", status_code=303)


@app.get("/login", response_class=HTMLResponse)
def login_form():
    return """<form method="post" action="/login">
                <input name="email" placeholder="Email"><br>
                <input name="password" type="password" placeholder="Password"><br>
                <button type="submit">Login</button></form>"""


@app.post("/login")
def login(email: str = Form(...), password: str = Form(...)):
    if users.get(email) != password:
        raise HTTPException(status_code=401, detail="Incorrect data")
    token = str(uuid4())
    sessions[token] = email
    response = RedirectResponse(url="/me", status_code=303)
    response.set_cookie("token", token, path='/', httponly=True)
    return response


@app.get("/me", response_class=HTMLResponse)
def me_page(token: str = Header(None), token_cookie: str = Cookie(None, alias="token")):
    token_value = token_cookie or (token.replace("Bearer ", "") if token else "")
    email = sessions.get(token_value)
    if not email:
        return "<p>You are not logged in. <a href='/login'>Login</a></p>"
    return f"<p>You are logged in as: {email} <a href='/'>Logout</a></p></p>"


@app.get("/logout")
def logout(cookie_token: str = Cookie(None)):
    if cookie_token and cookie_token in sessions:
        del sessions[cookie_token]
    response = RedirectResponse(url="/", status_code=303)
    response.delete_cookie("token")
    return response

