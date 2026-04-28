import dotenv
import openai
import google.generativeai as genai
import anthropic
import os
import pandas as pd

# Suppress logging warnings
os.environ["GRPC_VERBOSITY"] = "ERROR"
os.environ["GLOG_minloglevel"] = "2"

dotenv.load_dotenv

open_api_key = os.getenv("OPENAI_API_KEY")
gemini_api_key = os.getenv("GEMINI_API_KEY")
anthropi_api_key = os.getenv("ANTHROPIC_API_KEY")

def openai_response():
    openai.api_key = open_api_key
    try:
        response = openai.chat.completions.create(
            model="gpt-4o-mini",
            temperature=0,
            messages= [
                {
                    "role": "system",
                    "content": "You are helpful assistant"
                },
                {
                    "role":"user",
                    "content": prompt
                }
            ]
        )
        return response
    except Exception as e:
        raise ValueError(f"OpenAI error: {e}")
    

def gemini_response():
    genai.configure(api_key=gemini_api_key)
    model = genai.GenerativeModel('gemini-1.5-flash')
    response = model.generate_content(prompt)
    return response

def anthropic_response():
        client = anthropic.Anthropic(api_key= anthropi_api_key)
        try:
            message = client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=1024,
                messages=
                    [
                    {"role": "user", "content": "Hello there."},
                    {"role": "assistant", "content": "Hi, I'm Claude. How can I help you?"},
                    {"role": "user", "content": prompt},
                    ] 
            )
           
            return message
        except Exception as e:
            raise ValueError(f"Anthropic error: {e}")    

prompt = input("Enter text prompt: ")
openaiResponse = openai_response()
geminiResponse = gemini_response()
anthropicResponse = anthropic_response()

print("-----------------------------------------------------")
print("-----------------------OPENAI------------------------")
print(f"{openaiResponse.choices[0].message.content}\n")

print("-----------------------------------------------------")
print("-----------------------GEMINI------------------------")
print(f"{geminiResponse.text}\n")


print("-----------------------------------------------------")
print("----------------------ANTHROPIC----------------------")
print(f"{anthropicResponse.content[0].text}\n")

print(f"Tokens consumption:\n")
            
usageTable = pd.DataFrame({'Name': ['Input tokens','Output tokens', 'Total tokens', 'Stop reason'], 
                          'Gemini': [geminiResponse.usage_metadata.prompt_token_count,geminiResponse.usage_metadata.candidates_token_count,geminiResponse.usage_metadata.total_token_count,geminiResponse.candidates[0].finish_reason],
                          'OpenAI': [openaiResponse.usage.prompt_tokens,openaiResponse.usage.completion_tokens,openaiResponse.usage.total_tokens,openaiResponse.choices[0].finish_reason],
                          'Anthropic': [anthropicResponse.usage.input_tokens, anthropicResponse.usage.output_tokens, (anthropicResponse.usage.input_tokens + anthropicResponse.usage.output_tokens),anthropicResponse.stop_reason]
                          }
                         )
print(usageTable)