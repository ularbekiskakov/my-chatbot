from fastapi import FastAPI
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langgraph.prebuilt import create_react_agent
from ddgs import DDGS
from dotenv import load_dotenv
import ast
import operator

load_dotenv()

app = FastAPI()

OPS = {ast.Add: operator.add, ast.Sub: operator.sub,
       ast.Mult: operator.mul, ast.Div: operator.truediv,
       ast.USub: operator.neg}

def calc(node):
    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
        return node.value
    if isinstance(node, ast.BinOp):
        return OPS[type(node.op)](calc(node.left), calc(node.right))
    if isinstance(node, ast.UnaryOp):
        return OPS[type(node.op)](calc(node.operand))
    raise ValueError("Недопустимое выражение")

@tool
def calculator(expression: str) -> str:
    """Вычисляет математическое выражение."""
    try:
        return str(calc(ast.parse(expression, mode="eval").body))
    except Exception:
        return "Ошибка в выражении"

@tool
def search(query: str) -> str:
    """Ищет информацию в интернете."""
    with DDGS() as ddgs:
        results = list(ddgs.text(query, max_results=3))
    if not results:
        return "Ничего не найдено"
    return "\n".join([r["title"] + ": " + r["body"] for r in results])

llm = ChatOpenAI(model="gpt-4o-mini")

agent = create_react_agent(
    model=llm,
    tools=[calculator, search],
    prompt="Ты AI-наставник по имени Понедельник. Отвечаешь на русском."
)

class Message(BaseModel):
    text: str

@app.post("/chat")
def chat(message: Message):
    response = agent.invoke({"messages": [{"role": "user", "content": message.text}]})
    return {"reply": response["messages"][-1].content}