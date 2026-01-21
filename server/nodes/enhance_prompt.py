from server.state import GraphState
from server.llm._llm import __get_llm

from langchain_core.output_parsers import StrOutputParser
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from server.prompts.systemPrompt import enhance_system_prompt

# 
async def enhance_prompt(state: GraphState):
    llm = __get_llm(
        streaming=False
    )
    question = state["question"]
    generation_chain = llm | StrOutputParser()
    response = await generation_chain.ainvoke([SystemMessage(content=enhance_system_prompt), HumanMessage(content=question)])

    # response = "Please create a 2-slide PowerPoint presentation on Travis Scott. The first slide should provide an overview of his background, including key information about his early life, musical career, and major achievements. The second slide should focus on his influence in the music industry, notable collaborations, and any significant cultural impact he has made. Use bullet points for clarity and ensure the information is concise and engaging."

    return {
        "enhanced_prompt": response
    }
