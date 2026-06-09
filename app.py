from graph import graph

from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown

console = Console()


def main():

    pdf_path = input(
        "Enter PDF path: "
    ).strip()

    try:

        result = graph.invoke(
            {
                "pdf_path": pdf_path
            }
        )

    except Exception as e:

        console.print(
            Panel(
                str(e),
                title="Error"
            )
        )

        return

    paper_info = result["paper_info"]

    console.print(
        Panel(
            f"""
Title: {paper_info.title}

Domain: {paper_info.domain}

Problem Statement:
{paper_info.problem_statement}

Methodology:
{paper_info.methodology}

Contributions:
{chr(10).join(f"- {c}" for c in paper_info.contributions)}
            """.strip(),
            title="Paper Analysis"
        )
    )

    console.print(
        Panel(
            Markdown(result["explanation"]),
            title="Research Paper Explanation"
        )
    )


if __name__ == "__main__":
    main()