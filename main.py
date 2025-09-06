from dotenv import load_dotenv
from typing import Annotated,Literal
from langgraph.graph import StateGraph , START , END
from langgraph.graph import add_messages
from langchain.chat_models import init_chat_model
from pydantic import BaseModel ,Field
from typing import TypedDict

load_dotenv()

llm=init_chat_model(
    model="anthropic.claude-2",
)

class State(TypedDict):
    messages:Annotated[list,add_messages]
    

graph_builder = StateGraph(State)

def chatbot(state: State):
    return {"messages": llm.invoke(state["messages"])}

graph_builder.add_node("chatbot",chatbot,inputs=["messages"],outputs=["messages"])
graph_builder.add_edge(START,"chatbot")
graph_builder.add_edge("chatbot",END)

graph = graph_builder.compile()

user_inout = input("Enter A Message")




state = graph.invoke({"messages":[{"role":"user","content":user_inout}]})

print(state["messages"])

 





