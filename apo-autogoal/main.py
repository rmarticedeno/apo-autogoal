
from openai import OpenAI
from datasets import load_from_disk
from algorithms import LLMOracle, NumericResultPrompt
from prompt import FewShotPrompt, NumericParserPrompt
from autogoal.ml import AutoML
from autogoal.kb import Sentence, Seq, Discrete
from autogoal.search import RichLogger
from llm import LLM
from ape import simple_ape
import re

chat = LLM(0)

# ## MultiArith

# dataset = load_from_disk('datasets/MultiArith')
# pad = dataset['test'].to_pandas()
# train = dataset['train'].to_pandas()

# prompt = FewShotPrompt(train, 3)
# #parser_prompt = NumericParserPrompt(train, 1)

# fail = 0
# correct = 0

# for index, row in pad.iterrows():
#     #data = chat.sendMessage(prompt.make_prompt(row['question']), "You are a helpful assistant that analyzes math problems and responds in json format.")
#     data = chat.sendMessage(row['question'], "You are a helpful assistant that analyzes math problems and responds in json format. Think step by step")
#     integer_strings = re.findall(r'\d+', data)
#     #ans = chat.sendMessage(parser_prompt.make_prompt(data))
#     print(integer_strings)
#     print(data)
#     print(row['#'])
#     if row['final_ans'] in integer_strings:
#         correct += 1
#         print('correct')
#     else:
#         fail += 1
#         #print(row['final_ans'], data[-100:])
#         print('fail')

# print(correct, fail)

## Aqua-Rat

# aqua_rat = load_from_disk('datasets/Aqua-Rat-tokenized')

# pad = aqua_rat['test'].to_pandas()
# train = aqua_rat['train'].to_pandas()

# #prompt = FewShotPrompt(train, 3)
# #parser_prompt = NumericParserPrompt(train, 1)

# fail = 0
# correct = 0

# for index, row in pad.iterrows():
#     q = row['question']
#     o = row['options']
#     message = f'Respond wich is the valid option given this question: {q} and this options {o}'

#     #data = chat.sendMessage(prompt.make_prompt(row['question']), "You are a helpful assistant that analyzes math problems and responds in json format.")
#     data = chat.sendMessage(message, "You are a helpful assistant that analyzes math problems")
#     print(data)
#     print(row['correct'])
#     if row['correct'] in data:
#         correct += 1
#         print('correct')
#     else:
#         fail += 1
#         #print(row['final_ans'], data[-100:])
#         print('fail')

# print(correct, fail)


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