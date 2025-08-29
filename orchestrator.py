from llm_interface import get_llm
from agents.agent_researcher import ResearcherAgent
from agents.agent_tutor import TutorAgent

def run_learning_session():
    llm = get_llm()

    #Agetn 1: Research data on topic from web
    researcher = ResearcherAgent(llm)
    topic_data = researcher.research("Python programming language")
    
    #Agent 2: Tutor to summarize coolected data from web
    tutor = TutorAgent(llm)
    print(tutor.explain(topic_data))
    