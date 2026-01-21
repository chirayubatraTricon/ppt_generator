from server.state import GraphState
from server.llm._llm import __get_llm

from langchain_core.output_parsers import StrOutputParser
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from server.prompts.systemPrompt import system_prompt

async def invokation(state: GraphState):
    enhanced_prompt = state["enhanced_prompt"]
    print("EP", enhanced_prompt)
    llm = __get_llm()
    print("1")
    generation_chain = llm | StrOutputParser()
    response = await generation_chain.ainvoke([SystemMessage(content=system_prompt), HumanMessage(content=enhanced_prompt)])
    generation = response

    return {
        "generation": generation,
    }


