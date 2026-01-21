import asyncio
from langgraph.graph import END, StateGraph

from .state import GraphState
from server.llm._llm import __get_llm
from server.nodes.invokation import invokation
from server.nodes.enhance_prompt import enhance_prompt

llm = __get_llm()



def _get_workflow_app():

    workflow = StateGraph(GraphState)

    workflow.add_node("ENHANCE", lambda state: asyncio.run(enhance_prompt(state)))
    workflow.add_node("INVOKATION", lambda state: asyncio.run(invokation(state)))

    workflow.set_entry_point("ENHANCE")
    workflow.add_edge("ENHANCE", "INVOKATION")
    workflow.add_edge("INVOKATION", END)

    app = workflow.compile()
    return app
