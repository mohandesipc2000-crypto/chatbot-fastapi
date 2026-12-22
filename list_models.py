# import os
# from dotenv import load_dotenv
# from openai import OpenAI

# load_dotenv()

# client = OpenAI(
#     api_key=os.environ.get("AVALAI_API_KEY"),
#     base_url="https://api.avalai.ir/v1"
# )

# print("در حال دریافت لیست مدل‌ها...\n")

# try:
#     models = client.models.list()
#     for model in models.data:
#         print(f"{model.id}  ({model.owned_by})")
#     print(f"\nتعداد کل مدل‌ها: {len(models.data)}")
# except Exception as e:
#     print(f"خطا: {e}")