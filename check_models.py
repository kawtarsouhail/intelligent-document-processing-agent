import os
import time

from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

names = [m.name.removeprefix("models/") for m in client.models.list() if "flash" in m.name]

for name in names[:8]:
    start = time.time()
    try:
        client.models.generate_content(model=name, contents="Say OK")
        print("OK  ", name, round(time.time() - start, 1), "s")
    except Exception as e:
        print("FAIL", name, type(e).__name__, str(e)[:70])
