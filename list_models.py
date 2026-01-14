import os
import sys
from google import genai

def main():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("Error: GEMINI_API_KEY is not set.")
        sys.exit(1)

    client = genai.Client(api_key=api_key)

    print("利用可能なモデル一覧:")
    try:
        # モデル一覧を取得
        for model in client.models.list():
            if 'generateContent' in model.supported_actions:
                print(f" - {model.name}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
