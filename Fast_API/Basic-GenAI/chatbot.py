from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain.agents import create_agent
from langchain_community.utilities import GoogleSerperAPIWrapper

search = GoogleSerperAPIWrapper()

llm = ChatGroq(model = "openai/gpt-oss-120b")


tools = [search.run]
prompt = "You are a user assistant and can search on google to answer users queries."

agent = create_agent(
    model = llm,
    tools = tools,
    system_prompt = prompt
)

query = "Who is the winner of the FIFA world cup 2026?"
response = agent.invoke(
    {"messages" : [{"role" : "user", "content" : query}]}
)

print(response["messages"][-1].content)