import os
from dotenv import load_dotenv
import google.generativeai as genai
from datetime import datetime
from rich.console import Console
from rich.prompt import Prompt

# Load .env
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))


HISTORY_FILE = "ai_baddie_history.txt"
MODEL_NAME = "models/gemini-2.5-pro" 

console = Console()
chat = genai.GenerativeModel(MODEL_NAME).start_chat(history=[])

 # Use a supported model name

def intro_banner():
    console.rule("[bold magenta]✨ AI Baddie Agent ✨")
    console.print("🤖 [bold cyan]Your AI-powered coding bestie, powered by Gemini!")
    console.print("💅 Type 'exit' to wrap it up and save your genius.")
    console.rule("")

def save_history(history):
    with open(HISTORY_FILE, "a") as f:
        f.write(f"\n--- New Session @ {datetime.now()} ---\n")
        for entry in history:
            role = entry['role'].upper()
            content = entry['parts'][0].text
            f.write(f"{role}: {content}\n")
        f.write("\n")

def main():
    intro_banner()

    while True:
        user_input = Prompt.ask("👩🏽‍💻 [bold green]You")
        if user_input.lower() in ['exit', 'quit']:
            console.print("\n[bold yellow]Saving your brilliance...📁")
            save_history(chat.history)
            console.print("[bold magenta]Session saved. Stay iconic 💅🏾\n")
            break

        try:
            response = chat.send_message(user_input)
            console.print("🤖 [bold blue]Gemini:", response.text)
        except Exception as e:
            console.print(f"[bold red]Oops! Something broke: {e}")

if __name__ == "__main__":
    main()
