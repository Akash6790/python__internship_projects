from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import random, string

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request, "password": None})

@app.post("/generate", response_class=HTMLResponse)
async def generate_password(
    request: Request,
    length: int = Form(...),
    lowercase: bool = Form(False),
    uppercase: bool = Form(False),
    digits: bool = Form(False),
    symbols: bool = Form(False),
    exclude: str = Form("")
):
    chars = ""
    if lowercase:
        chars += string.ascii_lowercase
    if uppercase:
        chars += string.ascii_uppercase
    if digits:
        chars += string.digits
    if symbols:
        chars += string.punctuation
    chars = ''.join([c for c in chars if c not in exclude])
    password = ''.join(random.choice(chars) for _ in range(length)) if chars else ""
    return templates.TemplateResponse("index.html", {"request": request, "password": password})
