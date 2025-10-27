import random

class NakliLLM:
    def __init__(self):
        print("LLM created")

    def predict(self, prompt):
        resp = [
            'delhi is the capital of india',
            'ipl is the circket league',
            'ai stands for aritifical intelligent'
        ]
        return {'response': random.choice(resp)}
    
class NakliPromptTemplate:
    def __init__(self, template, input_var):
        self.template = template
        self.input_var = input_var

    def format(self, input_dic):
        return self.template.format(**input_dic)

template = NakliPromptTemplate(
    template='write a poem about {topic}',
    input_var=['topic']
)

class NakliLLMChain:
    def __init__(self, llm, prompt):
        self.llm = llm
        self.prompt = prompt
    
    def run(self, input_dic):
        final_pro = self.prompt.format(input_dic)
        res = self.llm.predict(final_pro)

        return res['response']

