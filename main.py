"""
Device Troubleshooting Agent
----------------------------
An AI agent that connects to the Device Log MCP Server,
analyzes service logs, correlates activation flow, and explains issues
using an internal troubleshooting knowledge base.
"""

import os
from contextlib import asynccontextmanager
from fastapi import FastAPI

# Agno imports
from agno.agent import Agent
from agno.models.ollama import Ollama
from agno.vectordb.lancedb import LanceDb
from agno.knowledge.knowledge import Knowledge
from agno.knowledge.reader.markdown_reader import MarkdownReader
from agno.knowledge.chunking.fixed import FixedSizeChunking
from agno.knowledge.embedder.ollama import OllamaEmbedder
from agno.tools.mcp import MCPTools
from agno.os import AgentOS


# ==============================
# 1️⃣ Configure Embedder
# ==============================

embedder = OllamaEmbedder(id="llama3.2", dimensions=3072)


# ==============================
# 2️⃣ Configure Vector Database
# ==============================

vector_db = LanceDb(
    uri="lancedb",  # local folder for LanceDB storage
    table_name="device_troubleshooting",
    embedder=embedder
)


# ==============================
# 3️⃣ Create Knowledge Base
# ==============================

knowledge = Knowledge(
    name="Device Troubleshooting KB",
    vector_db=vector_db,
    max_results=10
)


# ==============================
# 4️⃣ Load Markdown Knowledge
# ==============================

async def load_knowledge_content():
    """Load troubleshooting knowledge from local markdown files."""
    md_path = os.path.join("knowledge", "troubleshooting.md")

    if not os.path.exists(md_path):
        print(f"⚠️ Knowledge file not found: {md_path}")
        return

    print(f"📚 Loading troubleshooting knowledge from: {md_path}")
    await knowledge.add_content_async(
        path=md_path,
        reader=MarkdownReader(
            chunking_strategy=FixedSizeChunking(chunk_size=1000)
        ),
        metadata={"type": "troubleshooting"}
    )
    print("✅ Knowledge content loaded successfully.")


# ==============================
# 5️⃣ Connect to MCP Server
# ==============================

tools = [
    MCPTools(
        transport="streamable-http",
        url="http://127.0.0.1:4000/mcp"
    )
]



# ==============================
# 6️⃣ Create AI Agent
# ==============================

agent = Agent(
    model=Ollama(id="llama3.2"),
    instructions=(
        "You are an AI Troubleshooting Assistant that analyzes device logs "
        "from activation-service, lan-service, wlan-service, and Kafka.\n\n"
        "When a user provides a device Serial Number, you must:\n"
        "1. Fetch logs from all services via MCP tools.\n"
        "2. Correlate the activation flow and detect anomalies.\n"
        "3. Use the knowledge base to explain the issue and suggest a fix.\n\n"
        "Your answers must be structured, concise, and technically accurate."
    ),
    tools=tools,
    knowledge=knowledge,
    search_knowledge=True,
    knowledge_filters={"type": "troubleshooting"},
    markdown=True,
)


# ==============================
# 7️⃣ Load knowledge on startup
# ==============================

@asynccontextmanager
async def lifespan(app):
    await load_knowledge_content()
    yield


# ==============================
# 8️⃣ Create AgentOS app
# ==============================

agent_os = AgentOS(
    agents=[agent],
    lifespan=lifespan,
)

app: FastAPI = agent_os.get_app()


# ==============================
# 9️⃣ Run server manually
# ==============================
# Start your app using:
#   uvicorn device_agent:app --host 0.0.0.0 --port 7777
#
# Once running, test at:
#   http://localhost:7777/docs
#
# Example question to the agent:
#   "Check device SN12345 and explain why WLAN failed."
