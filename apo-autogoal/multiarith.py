from datasets import load_from_disk
from prompt import FewShotPrompt
from llm import LLM
import re
from ape import simple_ape

chat = LLM(0)

## MultiArith

dataset = load_from_disk('datasets/MultiArith')
pad = dataset['test'].to_pandas()
train = dataset['train'].to_pandas()

q = [ row['question'] for _,row in train.iterrows()]
a = [ row['final_ans'] for _,row in train.iterrows()]

dtset = (q,a)

print(dtset)

result, demo_fn = simple_ape(dtset)

print(result)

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
#     #print(row['#'])
#     if row['final_ans'] in integer_strings:
#         correct += 1
#         print('correct')
#     else:
#         fail += 1
#         #print(row['final_ans'], data[-100:])
#         print('fail')

# print(correct, fail)