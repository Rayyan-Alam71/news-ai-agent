from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.duckduckgo import DuckDuckGoTools

from datetime import date

web_agent = Agent(
    name="Web Agent",
    role=f"Search the web for latest news, focusing on Geopolitics, Finance, Global stock market, Global financial markets, Indian stock market, War, AI, Technology, and Indian Politics for the date {date.today()}",
    model=OpenAIChat(id="gpt-4o"),
    tools=[DuckDuckGoTools()],
    instructions="Always include the source URLs for each news item. Present information factually, citing where the news is sourced from.\n"
    "Search for top 5 news for each sector",
    show_tool_calls=True,
    markdown=True,
)

relation_agent = Agent(
    name="Relation Analyzer",
    role="Analyze the interrelation between multiple news articles to identify common themes, dependencies, or causal links.",
    model=OpenAIChat(id="gpt-4o"),
    instructions=(
        "You will be given multiple news content with their source links.\n"
        "- Identify which stories are related.\n"
        "- Describe how they're connected (e.g., economic, political, technological).\n"
        - "Cluster them under shared themes like 'AI and Regulation' or 'Geopolitics and Energy'.\n"
        "- Output in a markdown-friendly format.\n"
        "- Highlight meaningful patterns across sectors."
    ),
    markdown=True
)

summarizer_agent = Agent(
    name="Summarizer",
    role="Summarizes news articles retrieved by the Web Agent into short, clear bullet points.",
    model=OpenAIChat(id="gpt-4o"),
    instructions=(
        "Summarize each news article into 200-300 words.\n"
        "Using the relatedness context between the news , include the relatedness of the news with its partner news in your summary\n"
        "Each summary should include the source URL.\n"
        "Put the source URL of each news as plain text in the respective news\n"
        "Maintain a neutral tone."
    ),
    markdown=True
)


writer_agent = Agent(
    name="Writer",
    role="Create a well-written news digest from the summarized news.",
    model=OpenAIChat(id="gpt-4o"),
    instructions=(
        "Use the summarized news articles to write a coherent, structured news brief for the day.\n"
        "Put the source URL of each news as plain text in the respective news."
        "Organize content into categories (e.g., Geopolitics, Finance, AI, Tech, Indian Politics).\n"
        "Use a journalistic, formal, and engaging tone.\n"
        "Cite sources where relevant.\n"
        "Format content using markdown for readability."
    ),
)


agent_team = Agent(
    team=[web_agent,relation_agent, summarizer_agent, writer_agent],
    model=OpenAIChat(id="gpt-4o"),
    instructions=(
        "Work together to answer high-level questions by:\n"
        "- Web Agent: Finding recent financial/market data from reputable sources.\n"
        "- Summarizer: Structuring findings into clean, concise points.\n"
        "- Writer: Writing a final answer using markdown, tables, and proper sourcing.\n"
        "Focus strictly on factual content. If data is unavailable, state that."
    ),
    show_tool_calls=True,
    markdown=True,
)

agent_team.print_response("What are the latest updates across the globe. Focus on Geopolitics, Finance, AI, Tech, Indian Politics", stream=True)

