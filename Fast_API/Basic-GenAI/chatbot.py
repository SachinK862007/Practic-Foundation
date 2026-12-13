from dotenv import load_dotenv
load_dotenv()
from langserve import add_routes
from fastapi import FastAPI
#from langserver import add_routes

from langchain_groq import ChatGroq
from langchain.agents import create_agent
from langchain_community.utilities import GoogleSerperAPIWrapper

search = GoogleSerperAPIWrapper()

llm = ChatGroq(model = "openai/gpt-oss-20b")


tools = [search.run]
prompt = "You are a user assistant and can search on google to answer users queries."

agent = create_agent(
    model = llm,
    tools = tools,
    system_prompt = prompt
)

#

#app = FastAPI(
#    title = "MY AI Agent"
#)
#
#add_routes(
#    app,
#    agent,
#    path = "/agent"
#)





#query = "Who is the winner of the FIFA world cup 2026?"
#response = agent.invoke(
#    {"messages" : [{"role" : "user", "content" : query}]}
#)
#
#print(response["messages"][-1].content)