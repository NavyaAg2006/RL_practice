from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv(override=True)
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

print("Key loaded:", bool(os.getenv("OPENAI_API_KEY")))

for model in client.models.list().data:
    print(model.id)