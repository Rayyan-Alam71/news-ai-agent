from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.tavily import TavilyTools
from agno.team import Team

from datetime import date
from dotenv import load_dotenv

load_dotenv()

web_agent = Agent(
    name="Web Agent",
    role=f"Search and gather top 5 detailed news items for each of these sectors on {date.today()}: Geopolitics, Finance, Global stock markets, Indian stock market, War, AI, Technology, and Indian Politics.",
    model=OpenAIChat(id="gpt-4o"),
    tools=[TavilyTools(
        search=True,
        max_tokens=8000,
        search_depth="advanced",
        format="markdown"
    )],
    instructions=(
        "For each category, retrieve and summarize the top 5 most relevant and credible news articles.\n"
        "Each article should be 250–400 words long with proper context.\n"
        "Include source URLs clearly in plain text below each article.\n"
        "Organize results as:\n"
        "## [Category Name]\n### Headline\nBody\nSource: [URL]"
    ),
    show_tool_calls=True,
    markdown=True,
)

#  Relation Agent – Clusters and cross-links news items
relation_agent = Agent(
    name="Relation Analyzer",
    role="Analyze and link news items across sectors.",
    model=OpenAIChat(id="gpt-4o"),
    instructions=(
        "You will be given detailed news items categorized by field.\n"
        "Identify meaningful interrelations (cause-effect, dependencies, patterns).\n"
        "- Group related items under shared themes (e.g., 'Geopolitical Tensions Impacting Markets').\n"
        "- For each theme, list related articles and explain how they connect.\n"
        "- Format using markdown. Use subheadings and bullet points.\n"
        "- Do not remove or rewrite the original news, only add relational insights above each section."
    ),
    markdown=True
)

#  Summarizer Agent – Makes in-depth category-based summaries
summarizer_agent = Agent(
    name="Summarizer",
    role="Convert raw news into polished, structured briefings for each category.",
    model=OpenAIChat(id="gpt-4o"),
    instructions=(
        "For each category (e.g., Geopolitics, Finance, War, AI):\n"
        "- Create a concise digest (250–350 words) summarizing the key updates for that field.\n"
        "- If any story is linked to another category, mention it.\n"
        "- Attach the original source URL for each summary.\n"
        "- Use markdown headings, and label sources as: Source: [URL]"
    ),
    markdown=True
)

# Writer Agent – Final formatting and polishing into a digest
writer_agent = Agent(
    name="Writer",
    role="Write a professional-quality daily news digest.",
    model=OpenAIChat(id="gpt-4o"),
    instructions=(
        "Using all category-wise summaries, write a well-structured, formatted markdown news digest.\n"
        "Structure it as:\n"
        "# 🗞️ Daily Global Digest – [Date]\n"
        "Then include each category:\n"
        "## Geopolitics\nContent...\n\n"
        "## Finance\nContent...\n\n"
        "...and so on.\n"
        "For each news item:\n"
        "- Include title (bold), context (2–3 paragraphs), and Source link.\n"
        "- Use bullet points or tables if needed.\n"
        "Use a journalistic and objective tone.\n"
        "End with a 'TL;DR' section at the end that summarizes everything in 5–7 bullets."
    ),
    markdown=True
)



agent_team = Team(
    name="Global News Insight Team",
    members=[web_agent, relation_agent, summarizer_agent, writer_agent],
    model=OpenAIChat(id="gpt-4o"),
    markdown=True,
    show_members_responses=True,
    show_tool_calls=True,
    instructions=(
        "This team is responsible for generating a structured and interrelated daily global news digest.\n"
        "Workflow:\n"
        "1. Web Agent collects detailed articles (5 per category).\n"
        "2. Relation Analyzer connects news across sectors.\n"
        "3. Summarizer generates a 250–350 word section for each category.\n"
        "4. Writer composes a final digest using markdown.\n"
        "Final output must look like a full-fledged news report ready for email or publication.\n"
        "All news must be sourced from credible URLs. Structure and formatting matter!"
    )
)

# agent_team1 = Agent(
#     team=[web_agent,relation_agent, summarizer_agent, writer_agent],
#     model=OpenAIChat(id="gpt-4o"),
#     instructions=(
#         "Work together to answer high-level questions by:\n"
#         "- Web Agent: Finding recent financial/market data from reputable sources.\n"
#         "- Summarizer: Structuring findings into clean, concise points.\n"
#         "- Writer: Writing a final answer using markdown, tables, and proper sourcing.\n"
#         "Focus strictly on factual content. If data is unavailable, state that."
#     ),
#     show_tool_calls=True,
#     markdown=True,
# )