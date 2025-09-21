from abc import ABC, abstractmethod
from pandas import DataFrame
import random 
import json
import re

class PromptBase(ABC):

    @abstractmethod
    def make_prompt(self, example: str) -> str:
        pass

class FewShotPrompt(PromptBase):

    def __init__(self, dtset: DataFrame, amount_of_examples: int = 1):
        numbers = range(0, len(dtset.index))
        choices = random.sample(numbers, amount_of_examples)
        examples = dtset.iloc[choices]
        self.template = f"You are an ml model, with theese json examples: "
        for x in range(0, amount_of_examples):
            q = examples.iloc[x]["question"]
            a = examples.iloc[x]["final_ans"]
            self.template += f"Input: {q} Output: {a} "
        self.template += "Solve: "

    def make_prompt(self, example):
        return self.template + example
    

class NumericParserPrompt(PromptBase):

    def __init__(self, dtset: DataFrame, amount_of_examples: int = 1):
        q = dtset.iloc[0]["question"]
        a = dtset.iloc[0]["final_ans"]

        _json = { "question": q, "answer": a}
        prompt = json.dumps(_json)

        self.template = lambda ans: f"""You are an ml model that extracs numerical answers from sentences, whit this json example: 
        {prompt}
        Which is the answer of 
        {ans} ?
        """

    def make_prompt(self, example):
        return self.template(example)