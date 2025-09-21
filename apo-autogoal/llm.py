from openai import OpenAI
import logging
import yaml
import re

class LLM:

    def __init__(self, instance: int, temperature: float = 1):
        if temperature >=2 or temperature <= 0:
            self.temperature = None
        self.temperature = temperature

        with open("llmproviders.yml") as f:
            cfg = yaml.load(f, Loader=yaml.FullLoader)

        api_url = ""
        model = ""
        max_tokens = 0
        auth_token = ""
        
        option = [ x for x in cfg["providers"].keys()][instance]
        for config in cfg["providers"][option]:
            if "api" in config.keys():
                api_url = config["api"]
            if "model" in config.keys():
                model = config["model"]
            if "token" in config.keys():
                auth_token = config["token"]
            if max_tokens in config.keys():
                max_tokens = config["max_tokens"]
            api_url = cfg["providers"][option][0]["api"]
            model = cfg["providers"][option][1]["model"]


        logging.basicConfig(
            filename=f"logs/{option}.log",
            level=logging.INFO,
            encoding="utf-8",
            filemode="a",
            format="{asctime} {message}",
            style="{",
            datefmt="%Y-%m-%d %H:%M",
        )
        self.api_url = api_url
        self.model = model
        self.max_tokens = max_tokens
        self.used_tokens = 0
        

        self.logger = logging.getLogger('providers')

        self.client = OpenAI(
            api_key=auth_token,
            base_url=api_url
        )

    def sendMessage(self, prompt: str, system_prompt: str = None) -> str:
        self.logger.info(f"System Prompt: {system_prompt}")

        messages = []

        if system_prompt != None:
            messages.append({"role": "system", "content": system_prompt})

        self.logger.info(f"User Promtp: {prompt}")
        
        messages.append({"role": "user", "content": f"{prompt}"})

        response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                stream=False,
                temperature=self.temperature,
            )
        
        self.used_tokens += response.usage.total_tokens

        self.logger.info(f"Answer: {response.choices[0].message.content}")

        return response.choices[0].message.content