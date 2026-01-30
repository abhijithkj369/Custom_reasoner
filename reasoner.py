import requests
import json
import re  # New library for text patterns

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3" # Keep this as the model that worked for you

def query_ollama(prompt):
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0.0  # <--- ADD THIS. Makes the model deterministic.
        }
    }
    try:
        response = requests.post(OLLAMA_URL, json=payload)
        response.raise_for_status()
        return response.json()['response']
    except Exception as e:
        return f"Error: {e}"

def parse_response(raw_text):
    """
    Splits the raw text into 'Thinking' and 'Answer'
    """
    # We look for content inside <thinking> tags
    think_pattern = r"<thinking>(.*?)</thinking>"
    
    match = re.search(think_pattern, raw_text, re.DOTALL)
    
    if match:
        # If we found tags, extract the thought
        thought_process = match.group(1).strip()
        # The answer is everything AFTER the closing tag
        final_answer = raw_text.split("</thinking>")[-1].strip()
    else:
        # Fallback if the model forgot the tags
        thought_process = "No reasoning trace found."
        final_answer = raw_text
        
    return thought_process, final_answer

# --- Main Application Loop ---
if __name__ == "__main__":
    print(f"--- Local Reasoner ({MODEL_NAME}) ---")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            break
            
        # The System Prompt
        # The System Prompt - Version 2 (Structured)
        # The System Prompt - Version 3 (Few-Shot)
        system_instruction = """
        You are a precise logic engine. You solve problems by tracking physical states.
        
        RULES:
        1. You can ONLY use the objects given in the prompt. Do not invent buckets or containers.
        2. You can ONLY perform valid actions (Fill, Empty, Pour from A to B).
        
        EXAMPLE FORMAT:
        <thinking>
        Action 1: Fill the 5-gallon jug.
        State: Jug A (5gal) = 5, Jug B (3gal) = 0
        Check: Goal is 4. Not met.
        
        Action 2: Pour Jug A into Jug B until B is full.
        State: Jug A = 2 (5-3), Jug B = 3
        Check: Goal is 4. Not met.
        </thinking>
        [Final Answer]
        """
        
        full_prompt = f"{system_instruction}\n\nUser Question: {user_input}"
        
        print("\nThinking...", end="", flush=True)
        raw_response = query_ollama(full_prompt)
        
        # This is where the magic happens: Separation
        thought, answer = parse_response(raw_response)
        
        # Clear the "Thinking..." text
        print("\r" + " " * 20 + "\r", end="") 

        # Display the output cleanly
        print(f"\n🧠 INTERNAL THOUGHT:\n{'-'*20}\n{thought}\n{'-'*20}")
        print(f"\n📢 FINAL ANSWER:\n{answer}\n")
        print("="*50)