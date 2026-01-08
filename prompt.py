import os

from google import genai

from dotenv import load_dotenv
load_dotenv()
import json
from pathlib import Path


API_KEY = os.getenv('API_KEY')
BASE_DIR = Path(__file__).parent
BASE_COLETAS =   'coletas/'
BASE_RESPOSTAS = 'respostas/'
MODEL = "gemini-3-flash-preview"  


file = Path('cenarios.json')
with file.open(encoding='utf-8') as f:
    data = json.load(f)

print(data)

def main():

    for chave, valor in data.items():
        OUT_TXT = BASE_RESPOSTAS + f"Resposta-{chave}"
        DATA_FILE = BASE_COLETAS + chave
        PROMPT_FILE = "prompt.txt" 

        base_prompt = open(PROMPT_FILE, "r", encoding="utf-8").read()
        base_prompt = base_prompt.replace("{{CENARIO}}", valor)
        data_text = open(DATA_FILE, "r", encoding="utf-8").read()

        final_prompt = base_prompt + "\n" + data_text

        client = genai.Client(api_key=API_KEY)
        response = client.models.generate_content(
            model=MODEL,
            contents=final_prompt
        )

        answer = response.text or ""

        with open(OUT_TXT, "w", encoding="utf-8") as f:
            f.write(answer)


        print("Gerado:", OUT_TXT)

if __name__ == "__main__":
    main()
