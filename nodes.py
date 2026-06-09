from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

from state import PaperState
from paper_info import PaperInfo
from pdf_reader import extract_text_from_pdf

load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)

def read_pdf_node(state: PaperState):

    paper_text = extract_text_from_pdf(
        state["pdf_path"]
    )

    return {
        "paper_text": paper_text
    }

def analyze_paper_node(state: PaperState):

    structured_llm = llm.with_structured_output(
        PaperInfo
    )

    paper_info = structured_llm.invoke(
        f"""
        Analyze the following research paper.

        Extract:
        - title
        - research domain
        - problem statement
        - methodology
        - key contributions

        Research Paper:

        {state["paper_text"]}
        """
    )

    return {
        "paper_info": paper_info
    }

def explain_paper_node(state: PaperState):

    paper_info = state["paper_info"]

    explanation = llm.invoke(
        f"""
        You are a research mentor.

        Explain the following research paper
        to a 3rd-year Computer Science student.

        Title:
        {paper_info.title}

        Domain:
        {paper_info.domain}

        Problem:
        {paper_info.problem_statement}

        Methodology:
        {paper_info.methodology}

        Contributions:
        {paper_info.contributions}

        Structure the explanation as:

        1. What problem does this paper solve?
        2. Why is this problem important?
        3. How does the proposed method work?
        4. Key contributions
        5. Advantages
        6. Limitations
        7. Simple takeaway
        """
    )

    return {
        "explanation": explanation.content
    }
