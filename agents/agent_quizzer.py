from agentic_ai_first import prompts

class QuizzerAgent:
    def __init__(self, llm):
        self.llm = llm

    def quiz(self, topic: str) -> str:
        return self.llm.invoke(prompts.QUIZ_PROMPT.format(topic=topic))