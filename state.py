from typing import TypedDict
from paper_info import PaperInfo

class PaperState(TypedDict):
    pdf_path: str
    paper_text: str
    paper_info: PaperInfo
    explanation: str