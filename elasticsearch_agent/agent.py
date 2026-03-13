import os
import httpx
from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
from google.adk.tools.mcp_tool.mcp_toolset import (
    MCPToolset,
    StreamableHTTPConnectionParams
)
from google.adk.agents.remote_a2a_agent import RemoteA2aAgent

model_name = "bedrock/us.anthropic.claude-sonnet-4-5-20250929-v1:0"

playwright_tool = MCPToolset(
    connection_params=StreamableHTTPConnectionParams(
        url="http://localhost:8631/mcp"
    )
)

govguide_agent = RemoteA2aAgent(
    name="govguide",
    agent_card=f"{os.environ['ELASTICSEARCH_URL']}/api/agent_builder/agents/{os.environ['AGENT_ID']}/a2a/.well-known/agent.json",
    httpx_client=httpx.AsyncClient(
        headers={"Authorization": f"ApiKey {os.environ['ELASTICSEARCH_API_KEY']}"},
        timeout=httpx.Timeout(600.0),
    ),
)

root_agent = Agent(
    name="bedrock_agent",
    model=LiteLlm(model=model_name),
    instruction="You are a helpful assistant powered by AWS Bedrock.",
    tools=[playwright_tool],
    sub_agents=[govguide_agent]
)