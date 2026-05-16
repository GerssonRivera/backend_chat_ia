from schemas.chat_schema import InputMessage
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()



client = OpenAI(
  base_url="https://openrouter.ai/api/v1",
  api_key=os.getenv("OPENROUTER_API_KEY"),
)

def generate_response(data_in: InputMessage):
    message = data_in.message

    try:
        # response = "Aqui vendría la respuesta del modelo GPT"
        # First API call with reasoning
        # response = client.chat.completions.create(
        completion = client.chat.completions.create(
            model="openai/gpt-oss-20b:free",
            messages=[
                    {
                        "role": "system",
                        "content": "Eres un asistente que siempre responde en español, de forma clara y breve"
                    },
                    {
                        "role": "user",
                        "content": message
                    }
            ]
        )
        print("respuesta del modelo ", completion.choices[0].message.content)
        response = completion.choices[0].message.content
    except Exception as e:
        print(f"Error generating response: {e}")
        response = "Sorry, I could not generate a response at this time"

    return response
