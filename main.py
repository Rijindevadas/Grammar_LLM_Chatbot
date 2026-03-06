from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from grammar_model import check_grammar

app = FastAPI()

templates = Jinja2Templates(directory="templates")


@app.get("/")
def home(request: Request):
    return templates.TemplateResponse("chat.html", {"request": request, "response": ""})


@app.post("/chat")
def chat(request: Request, message: str = Form(...)):

    result = check_grammar(message)

    return templates.TemplateResponse(
        "chat.html",
        {"request": request, "response": result}
    )