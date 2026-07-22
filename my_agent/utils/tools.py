from langchain_community.tools.tavily_search import TavilySearchResults
#from langgraph.mcp import MCPClient
from langchain_mcp_adapters.client import MultiServerMCPClient

mcp = MultiServerMCPClient("https://dmcp-server.deno.dev/sse")
tools = [TavilySearchResults(max_results=1), mcp.get_tool("python")]

#tools = [TavilySearchResults(max_results=1)]