import os
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch

from langgraph.graph import StateGraph, START, END, MessagesState
from langchain.agents import create_agent

load_dotenv()

llm=ChatOpenAI(api_key=os.getenv("GEMINI_API_KEY"),model="gemini-3.1-flash-lite",base_url="https://generativelanguage.googleapis.com/v1beta/openai/")
search_tool = TavilySearch(max_results=5)
class State(MessagesState):
    plan: str
    research: str
    evaluation: str
    report: str
    retries: int
def planner(state: State):

    question = state["messages"][-1].content

    prompt = f"""
    You are a research planner.

    The user's question is:
    {question}

    Create a concise research plan.

    The plan should include:
    - Main topics to investigate
    - Important facts to collect
    - Statistics if applicable
    - Reliable sources to look for

    Return only the research plan.
    """

    response = llm.invoke(prompt)

    return {
        "plan": response.content
    }

research_agent=create_agent(
    model="google_genai:gemini-3.1-flash-lite",
    system_prompt="You are a Senior Researcher.",
    tools=[search_tool]
)
def researcher(state: State):
    question = state["messages"][-1].content
    plan = state["plan"]

    prompt = f"""
    User Question:
    {question}

    Research Plan:
    {plan}

    Execute the research plan using the available tools.
    Return detailed research notes with citations.
    """

    response = research_agent.invoke({
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ]
    })

    return {
        "research": response["messages"][-1].content,
        "retries": state.get("retries", 0) + 1
    }
def evaluator(state: State):

    prompt = f"""
    You are a research evaluator.

    Research Plan:
    {state["plan"]}

    Research Findings:
    {state["research"]}

    Determine whether the research completely satisfies the plan.

    If it is complete, respond exactly like this:

    YES

    If it is not complete, respond like this:

    NO
    Missing:
    - ...

    Do not write anything else.
    """

    response = llm.invoke(prompt)

    return {
        "evaluation": response.content
    }

def should_continue(state: State):

    if state["evaluation"].startswith("YES"):
        return "reporter"

    if state.get("retries", 0) >= 2:
        return "reporter"

    return "researcher"

def reporter(state: State):

    prompt = f"""
    You are a professional research report writer.

    Using the research findings below, generate a well-structured report.

    Research Plan:
    {state["plan"]}

    Research Findings:
    {state["research"]}

    Your report should contain:

    # Title

    ## Executive Summary

    ## Main Findings

    ## Key Statistics (if available)

    ## Conclusion

    ## References / Sources

    Make the report professional, concise, and easy to read.
    Use Markdown formatting.
    """

    response = llm.invoke(prompt)

    return {
        "report": response.content
    }


builder=StateGraph(State)
builder.add_node('planner',planner)
builder.add_node('researcher',researcher)
builder.add_node('evaluator',evaluator)
builder.add_node('reporter',reporter)

builder.add_edge(START,'planner')
builder.add_edge('planner','researcher')
builder.add_edge('researcher','evaluator')
builder.add_conditional_edges(
    "evaluator",
    should_continue,
    {
        "researcher": "researcher",
        "reporter": "reporter"
    }
)
builder.add_edge('reporter',END)

graph=builder.compile()
png = graph.get_graph().draw_mermaid_png()

with open("graph.png", "wb") as f:
    f.write(png)

print("Graph saved as graph.png")
prompt = input("Enter a Research Topic: ")

response = graph.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ]
    }
)

with open("report.md", "w", encoding="utf-8") as f:
    f.write(response["report"])

print("✅ Report written to report.md")