import os
from dotenv import load_dotenv
from openai import OpenAI
import argparse
from prompts import system_prompt
from call_function import call_function, available_functions
import sys


load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")
if api_key is None:
    raise RuntimeError("OPENROUTER_API_KEY is not set in the environment variables.")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)





parser = argparse.ArgumentParser(
                   prog='ProgramierBot',
                    description='He looks at your programming at looks if it works or not. If it does not work he will give you a hint on how to fix it.',
                    epilog='Made by Boot.dev/BlackFi3r')

parser.add_argument("user_prompt", type=str, help="User prompt")           # positional argument
parser.add_argument('--count')      # option that takes a value
parser.add_argument('--verbose',
                    action='store_true', help="Enable verbose output")  # on/off flag

args = parser.parse_args()


messages = [
  {"role": "system", "content": system_prompt},
  {"role": "user", "content": args.user_prompt},
]

for _ in range(20):
  response = client.chat.completions.create(
    model="openrouter/free",
    messages=messages,
    tools=available_functions,
    temperature=0)

  message = response.choices[0].message
  messages.append(message)
  

  if not message.tool_calls:
    print(message.content)
    break
  else:
    for tool_call in message.tool_calls:
      result_message = call_function(tool_call, args.verbose)
      messages.append(result_message)
      if not result_message["content"]:
        raise Exception("function returned no content")
      if args.verbose:
        print(f"-> {result_message['content']}")
        
else:
  print("Master, I have exhausted my 20 attempts and could not complete your quest.")
  sys.exit(1)
       







