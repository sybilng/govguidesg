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
    description=(
            "Specialist agent that searches Singapore government support schemes "
            "using ELSER semantic search and ES|QL eligibility filtering. "
            "Returns scheme details including title, eligibility, what the scheme "
            "provides, how to apply, and the official source_url. "
            "Delegate ALL scheme-related questions to this agent."
        ),
    agent_card=f"{os.environ['KIBANA_URL']}/api/agent_builder/a2a/{os.environ['AGENT_ID']}.json",
    httpx_client=httpx.AsyncClient(
        headers={"Authorization": f"ApiKey {os.environ['ELASTICSEARCH_API_KEY']}"},
        timeout=httpx.Timeout(600.0),
    ),
)

try:
    with open("system_prompt.md", 'r', encoding='utf-8') as file:
        system_prompt = file.read()
    print(system_prompt)
except:
    print("Unable to read system prompt")

root_agent = Agent(
    name="bedrock_agent",
    model=LiteLlm(model=model_name),
    instruction=system_prompt,
    tools=[playwright_tool],
    sub_agents=[govguide_agent]
)