import prompts

class TutorAgent:
    def __init__(self, llm):
        self.llm = llm

    def explain(self, topic: str) -> str:
        return self.llm.invoke(prompts.TUTOR_PROMPT.format(topic=topic))