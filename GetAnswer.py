from state import State
from client import llm
from langchain_core.messages import HumanMessage
from typing import AsyncGenerator



async def results(state: State) -> AsyncGenerator[str, None]:
    """
    Streams the LLM's generated answer using reranked results from a YouTube transcript.
    """

    query = state["TitledQuery"]
    video_title = state["vedioTitle"]
    reranked_docs = state["rerankedDocuments"]

    # Convert reranked results to readable chunks
    if isinstance(reranked_docs, list) and len(reranked_docs) > 0:
        reranked_text = ""
        for i, doc in enumerate(reranked_docs, start=1):
            # extract the inner text string
            if isinstance(doc.get("text"), dict):
                text_str = doc["text"].get("text", "")
                score = doc["text"].get("score", "")
            else:
                text_str = doc.get("text", "")
                score = doc.get("score", "")
            
            reranked_text += f"[Chunk {i}] (Score: {score})\n{text_str}\n---\n"
    else:
        reranked_text = "No reranked results available."

    # Build the structured prompt
    prompt = f"""
SYSTEM PROMPT (Role Definition):
You are an intelligent assistant specialized in understanding YouTube videos.
Your goal is to answer the user's question using only the provided reranked transcript excerpts.
Each excerpt represents the most relevant sections of the video.

You must:
- Derive your answer **only from the given content**. 
- If information is missing, respond honestly with “The video does not mention that specifically.”
- Present answers in a **clear, factual, and conversational** manner.
- Use reasoning and synthesis — do not just quote; explain concisely.
- If multiple chunks provide overlapping ideas, summarize them coherently.

---

CONTEXT INFORMATION
Video Title: {video_title}

User Query: {query}

Top Reranked Results:
{reranked_text}

---

INSTRUCTIONS:
1. Analyze the above chunks and understand their meaning.
2. Synthesize a single, coherent answer to the user’s query.
3. Keep tone: informative, neutral, and helpful.
4. If question is opinion-based, mention what the video suggests or implies.
5. Do not Provide too long or too short answers just stay too the point.

---

OUTPUT FORMAT:
Answer:
(Write your final, human-readable answer here)
"""

    # Stream the model output
    async for chunk in llm.astream([HumanMessage(content=prompt)]):
        if chunk.content:
            yield chunk.content



# response=llm.invoke(input="Hi? How are you?")
# print(response)


   
   