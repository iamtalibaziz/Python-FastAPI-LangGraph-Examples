from typing import TypedDict, List

class ArticleState(TypedDict):
    question: str
    plan: List[str]
    research: str
    outline: str
    draft: str
