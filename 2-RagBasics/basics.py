from langgraph.graph import StateGraph , START, END 
from typing import TypedDict

# state : shared through all the nodes 
class State(TypedDict):
    #all the values we want in state
    name : str 

# nodes : ech step of the graph map 
def my_node(state : State):
    # returns the partial dictionary of the updated value it changed in the state
    return{" "}

# wire everything together - StateGraph
# intialie builder with state scheme
builder = StateGraph(State)
# connect the nodes with add_node()
builder.add_node("my node" , my_node)
# connect edges Start->my_node->end
builder.add_edge(START,my_node)
builder.add_edge(my_node,END)
# to add conditional edges use .add_conditional_edges()

#compile the builder into graph 
graph = builder.compile()

# invoke the compiled builder-graph
result = graph.invoke({"name": "basic_graph_map"})

