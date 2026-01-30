import requests
import json

# Configuration
OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3"  # Change this if you are using 'mistral' or 'qwen'

def query_reasoner(user_input):
    # This is the "Magic" - The System Prompt that forces thinking
    system_instruction = """
    You are a deep-thinking AI. You explicitly separate your internal reasoning from your final answer.
    
    You must STRICTLY follow this format:
    1. Start with <thinking>
    2. Inside tags: Break down the problem, plan, and draft.
    3. Close with </thinking>
    4. Finally, provide the polished answer.
    """

    # We combine the system instruction with the user's specific question
    full_prompt = f"{system_instruction}\n\nUser Question: {user_input}"

    payload = {
        "model": MODEL_NAME,
        "prompt": full_prompt,
        "stream": False  # We turn off streaming to get the whole answer at once for now
    }

    try:
        response = requests.post(OLLAMA_URL, json=payload)
        response.raise_for_status() # Check for errors
        return response.json()['response']
        
    except requests.exceptions.RequestException as e:
        return f"Error connecting to Ollama: {e}"

# --- Main Execution ---
if __name__ == "__main__":
    question = "If I have 3 apples and eat one, then buy two more, how many do I have?"
    
    print(f"User: {question}")
    print("-" * 20)
    
    # Get the response
    result = query_reasoner(question)
    
    print(result)