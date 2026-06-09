from pydantic import BaseModel
from typing import List

class PaperInfo(BaseModel):
    title: str
    domain: str
    problem_statement: str
    methodology: str
    contributions: List[str]