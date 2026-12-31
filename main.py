from langgraph.graph import StateGraph, START , END 
from typing import TypedDict

class State(TypedDict): # data structure is ka naam State or ye state hai jo ki 
    name : str 
    greeting: str

def greeting_node1(state:State): # Node ki functionaly initial
    name = state["name"]
    greeting = f"hello {name} , how are you"
    return  {"greeting":greeting}

def greeting_nodel2(state:State):
    name="rahul"
    greeting = f"hello {name}, how are you"
    return {"greeting":greeting}

builder = StateGraph(State) # ye help karta hai graph banane main ,StateGraph ye fucntion hai

builder.add_node("greeting1",greeting_node1) # actual node hai 

builder.add_node("greeting2",greeting_nodel2)

builder.add_edge(START,"greeting1") 
builder.add_edge("greeting1","greeting2")
builder.add_edge("greeting2",END)
graph = builder.compile()

result = graph.invoke({"name":"Devesh"})
print(result)

print(graph.get_graph().draw_ascii())
# print(graph.get_graph().draw_mermaid_png(output_file_path="graph.png"))
