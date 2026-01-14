import os
import argparse
import sys
from pathlib import Path
from google import genai
from google.genai import types

def load_text(path):
    try:
        with open(path, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        return f"[Error reading {path}: {e}]"

def collect_files(base_dir):
    collected_data = []
    base_path = Path(base_dir)
    for file_path in base_path.rglob('*'):
        # ドットファイルやディレクトリを除外
        if file_path.is_file() and not file_path.name.startswith('.'):
            content = load_text(file_path)
            relative_path = file_path.relative_to(base_path)
            collected_data.append(f"--- FILE: {relative_path} ---\n{content}\n")
    return "\n".join(collected_data)

def main():
    parser = argparse.ArgumentParser(description='Gemini 2.5 Log Analyzer')
    parser.add_argument('target_dir', help='分析対象ディレクトリ')
    parser.add_argument('--sys_inst', help='システム指示ファイル')
    parser.add_argument('--prompt', help='プロンプトファイル')
    
    args = parser.parse_args()
    target_path = Path(args.target_dir)

    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("Error: GEMINI_API_KEY is not set.")
        sys.exit(1)
    
    client = genai.Client(api_key=api_key)

    # パスの決定
    sys_inst_path = Path(args.sys_inst) if args.sys_inst else target_path / ".instruction"
    prompt_path = Path(args.prompt) if args.prompt else target_path / ".prompt"

    system_instruction_text = load_text(sys_inst_path) if sys_inst_path.exists() else "あなたは優秀なSREです。"
    user_prompt_text = load_text(prompt_path) if prompt_path.exists() else "障害ログを分析してください。"
    
    log_context = collect_files(target_path)
    if not log_context:
        print(f"Error: No files found in {target_path}")
        sys.exit(1)

    full_content = f"{user_prompt_text}\n\n### 分析対象データ ###\n{log_context}"
    
    # print(f"Instruction: {system_instruction_text}")
    # print(f"Prompt: {user_prompt_text}")
    # print(f"full_content: {full_content}")

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=full_content,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction_text,
                temperature=0.1,
            )
        )
        print(response.text)
    except Exception as e:
        print(f"Error during API call: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
