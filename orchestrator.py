import asyncio
from BaseClass import BaseClass
from state import State
from Transcript import Trancript
from EmbbedingManager import EmbeddingManager
from SimilaritySearch import SimilaritySearch
from KeywordSearch import KeywordSearch
from Merger import MergeSearches
from Reranker import Reranker
from QueryCleaner import Querycleaner
from GetAnswer import results
import multiprocessing
# from multiprocessing import Pool, cpu_count, Manager, freeze_support

def execute_stage(args):
    cls, state = args
    cls.execute(state)
    return True


class orchestrator():
    def __init__(self):
        self.pipeline_1 = [
            Trancript(),       
            EmbeddingManager(),  
                     
        ]
        self.pipeline_2=[
            Querycleaner(),
            SimilaritySearch(),          # Stage 3 parallel
            KeywordSearch(),             # Stage 3 parallel
            MergeSearches(),             # Stage 4 solo
            Reranker()  
        ]
    

    def pipeline_1_execute(self, state: State)->dict:
        for node in self.pipeline_1:
            print(f"Running {node.__class__.__name__}")
            node.execute(state)
            if not state.get("isEnglishAvailable", True):
                return {"Massage":f"English Transcript of video {state.get('vedioTitle','Unknown')} is not available."}
        return state
    def pipline_2_execute(self,state:State)->State:
        for node in self.pipeline_2:
            print(f"Running {node.__class__.__name__}")
            node.execute(state)
            if not state.get("isEnglishAvailable", True):
                return {"Massage":f"English Transcript of video {state.get('vedioTitle','Unknown')} is not available."}
        return state
            


# if __name__ == "__main__":
#     # freeze_support()  # ✅ Required on Windows for multiprocessing
#     # manager = Manager()
#     sample_state = {
#         "link":"https://youtu.be/62wEk02YKs0",
#         "query": "What this Video is Explaining?",
#         "vedioTitle": "",
#         "TitledQuery":"",
#         "isEnglishAvailable": True,
#         # "originalTranscript": "",
#         "EnglishTranscript": "",
#         "SimilaritySearchResults": [],
#         "KeywordSearchResults": [],
#         "MergeResults": [],
#         "chunks": [],
#         "embeddings": [],
#         "rerankedDocuments": []
#     }

#     orch=orchestrator()
#     finalState=orch.execute(state=sample_state)
#     # output=asyncio.run(results(finalState))
#     # print(output)
#     for key, val in finalState.items():
#         print(f"{key} : {val}")