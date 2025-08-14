import logging
from fastapi import FastAPI
from pydantic import BaseModel
from graph import build_graph

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

app = FastAPI()
graph = build_graph()

class QuestionInput(BaseModel):
    question: str

@app.post("/generate-article")
async def generate_article(data: QuestionInput):
    initial_state = {
        "question": data.question,
        "plan": [],
        "research": "",
        "outline": "",
        "draft": ""
    }
    logging.info(f"Initial state: {initial_state}")

    result = graph.invoke(initial_state)
    logging.info(f"Final result: {result}")
    
    return {
        "question": data.question,
        "plan": result["plan"],
        "outline": result["outline"],
        "article": result["draft"]
    }
