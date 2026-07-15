# ResearchAgent

A research agent built using LangGraph that creates structured and comprehensive reports on any given research topic. 

## Overview
This project uses an agentic workflow to:
1. **Plan**: Creates a detailed research plan based on your topic.
2. **Research**: Uses search tools (like Tavily) to execute the plan and gather facts.
3. **Evaluate**: Assesses whether the collected research satisfies the initial plan. If not, it iterates to find more information.
4. **Report**: Generates a professional, well-structured final markdown report containing an executive summary, main findings, key statistics, and references.

The workflow graph is saved as `graph.png` and the final output is saved to `report.md`.

## Setup & Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Yaseen-Ahmad-Khan/ResearchAgent.git
   cd ResearchAgent
   ```

2. **Create a virtual environment (optional but recommended):**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On Mac/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Variables:**
   Create a `.env` file in the root directory and add your API keys:
   ```env
   # .env
   GEMINI_API_KEY=your_gemini_api_key_here
   TAVILY_API_KEY=your_tavily_api_key_here
   ```
   *Note: This project uses the Gemini API via the OpenAI-compatible endpoint. A Tavily API key is also required for the web search tool.*

## How to Run

Execute the main script:
```bash
python researchagent.py
```
You will be prompted to enter a research topic:
```
Enter a Research Topic: <type your topic here>
```

Wait for the agent to finish its planning, researching, evaluating, and reporting steps. Once complete, your comprehensive report will be available in the `report.md` file in the project directory!
