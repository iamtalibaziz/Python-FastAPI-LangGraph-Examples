import os
import logging
from dotenv import load_dotenv
from models import ArticleState
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-pro",
    temperature=0.3,
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

def planner_node(state: ArticleState) -> ArticleState:
    logging.info("Planner node: Starting")
    prompt = f"Create a plan to write an article on the topic: {state['question']}"
    plan_string = llm.invoke(prompt).content
    state["plan"] = [step.strip() for step in plan_string.split("\n")]
    logging.info(f"Planner node: Plan created: {state['plan']}")
    return state

def researcher_node(state: ArticleState) -> ArticleState:
    logging.info("Researcher node: Starting")
    prompt = f"Research the topic: {state['question']}"
    state["research"] = llm.invoke(prompt).content
    logging.info("Researcher node: Research complete")
    return state

def create_outline_node(state: ArticleState) -> ArticleState:
    logging.info("Outline creation node: Starting")
    prompt = f"Create an outline for the article using the research below:\n\n{state['research']}"
    state["outline"] = llm.invoke(prompt).content
    logging.info("Outline creation node: Outline created")
    return state

def writer_node(state: ArticleState) -> ArticleState:
    logging.info("Writer node: Starting")
    prompt = f"Write a short article using the outline below:\n\n{state['outline']}"
    state["draft"] = llm.invoke(prompt).content
    logging.info("Writer node: Article draft complete")
    return state
