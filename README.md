# Research Paper Explainer Agent

A LangGraph-based AI agent that analyzes research papers and generates beginner-friendly explanations.

## Features

* Extracts text from research paper PDFs
* Identifies:

  * Title
  * Research Domain
  * Problem Statement
  * Methodology
  * Key Contributions
* Generates structured explanations for students
* Uses Gemini 2.5 Flash for analysis
* Built using LangGraph workflows

## Tech Stack

* LangGraph
* LangChain
* Gemini 2.5 Flash
* Pydantic
* Rich
* PyPDF

## Workflow

PDF Input
→ Read PDF
→ Analyze Paper
→ Generate Explanation

## Installation

```bash
pip install -r requirements.txt
```

## Run

```bash
python app.py
```
