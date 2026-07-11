from dotenv import load_dotenv
import streamlit as st

from langchain.agents import create_agent
from langchain_mistralai import ChatMistralAI

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from tools import web_search, scrape_url



# ----------------------------------
# Load Environment Variables
# ----------------------------------

load_dotenv()

# ----------------------------------
# Model Setup
# ----------------------------------



st.write("Mistral Key Loaded:", bool(st.secrets.get("MISTRAL_API_KEY")))
llm = ChatMistralAI(
    model="mistral-small-latest",
    api_key=st.secrets["MISTRAL_API_KEY"],
    temperature=0,
)

# ----------------------------------
# Search Agent
# ----------------------------------

def build_search_agent():
    return create_agent(
        model=llm,
        tools=[web_search],
        system_prompt="""
        You are a professional web research agent.
        Search the internet and return accurate and relevant information.
        """
    )

# ----------------------------------
# Reader Agent
# ----------------------------------

def build_reader_agent():
    return create_agent(
        model=llm,
        tools=[scrape_url],
        system_prompt="""
        You are a research reader agent.
        Read the provided URLs carefully and extract useful information.
        """
    )

# ----------------------------------
# Writer Chain
# ----------------------------------

writer_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are an expert research writer. Write clear, structured and insightful reports."
    ),
    (
        "human",
        """
Write a detailed research report on the topic below.

Topic:
{topic}

Research Gathered:
{research}

Structure the report as:

1. Introduction

2. Key Findings
- Explain at least 3 important findings.

3. Conclusion

4. Sources
- List all URLs found in the research.

Write a detailed, factual and professional report.
"""
    )
])

writer_chain = (
    writer_prompt | llm | StrOutputParser()
)

# ----------------------------------
# Critic Chain
# ----------------------------------

critic_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a sharp and constructive research critic. Be honest and specific."
    ),
    (
        "human",
        """
Review the research report below and evaluate it strictly.

Report:
{report}

Respond in this exact format:

Score: X/10

Strengths:
- ...
- ...

Areas to Improve:
- ...
- ...

One line verdict:
...
"""
    )
])

critic_chain = (
    critic_prompt | llm | StrOutputParser()
)