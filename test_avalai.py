# import os
# from dotenv import load_dotenv
# from openai import OpenAI

# load_dotenv()

# client = OpenAI(
#     api_key=os.environ.get("AVALAI_API_KEY"),
#     base_url="https://api.avalai.ir/v1"
# )

# response = client.chat.completions.create(
#     model="gemini-3.1-flash-lite",
#     messages=[{"role": "user", "content": "سلام، تو کی هستی؟"}],
# )
# print(response.choices[0].message.content)