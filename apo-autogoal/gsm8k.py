from openai import OpenAI
from datasets import load_from_disk
from algorithms import LLMOracle, NumericResultPrompt
from prompt import FewShotPrompt, NumericParserPrompt
from autogoal.ml import AutoML
from autogoal.kb import Sentence, Seq, Discrete
from autogoal.search import RichLogger
from llm import LLM
import re

chat = LLM(0)

## GSM8K

aqua_rat = load_from_disk('datasets/gsm8k-main')

pad = aqua_rat['test'].to_pandas()
train = aqua_rat['train'].to_pandas()

fail = 0
correct = 0

for index, row in pad.iterrows():
    q = row['question']
    a = row['answer'].split('####')[1].strip()

    #data = chat.sendMessage(prompt.make_prompt(row['question']), "You are a helpful assistant that analyzes math problems and responds in json format.")
    data = chat.sendMessage(q, "You are a helpful assistant that analyzes math problems")
    print(data)
    print(a)
    if a in data:
        correct += 1
        print('correct')
    else:
        fail += 1
        #print(row['final_ans'], data[-100:])
        print('fail')

print(correct, fail)