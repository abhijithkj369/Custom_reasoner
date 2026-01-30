import requests
import json
import re

# Configuration
OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3:latest"  # Ensure this matches your installed model exactly!

def query_ollama(prompt):
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0.2  # Low temperature for logical consistency
        }
    }
    try:
        response = requests.post(OLLAMA_URL, json=payload)
        if response.status_code != 200:
            return f"Error: {response.status_code} - {response.text}"
        return response.json()['response']
    except requests.exceptions.RequestException as e:
        return f"Connection Error: {e}"

# --- The 3 Steps of Reflexion ---

def step_1_draft(user_input):
    print("\n🔵 Step 1: Drafting initial solution...")
    prompt = f"""
    You are a logic puzzle solver. 
    Solve this problem step-by-step. Show your work clearly.
    
    Problem: {user_input}
    """
    return query_ollama(prompt)

def step_2_critique(user_input, draft_response):
    print("\n🟠 Step 2: Critiquing the draft...")
    prompt = f"""
    You are a strict logic verifier. Review the following solution for errors.
    
    Original Problem: {user_input}
    Proposed Solution: {draft_response}
    
    CRITICAL INSTRUCTIONS:
    1. Did the solution invent objects not in the prompt (like extra buckets)?
    2. Is the math correct at every step?
    3. Does the final state match the goal?
    
    Output strictly in this format:
    Critique: [List the errors here. If none, say "The solution is correct."]
    """
    return query_ollama(prompt)

def step_3_refine(user_input, draft_response, critique):
    print("\n🟢 Step 3: Refining the final answer...")
    prompt = f"""
    You are an expert editor. Rewrite the solution to be perfect, fixing the errors identified in the critique.
    
    Original Problem: {user_input}
    Flawed Draft: {draft_response}
    Critique: {critique}
    
    Please provide the CORRECTED, step-by-step solution now.
    """
    return query_ollama(prompt)

# --- Main Loop ---
if __name__ == "__main__":
    print(f"--- Self-Correcting Reasoner ({MODEL_NAME}) ---")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            break
        
        # 1. Draft
        draft = step_1_draft(user_input)
        
        # 2. Critique
        critique = step_2_critique(user_input, draft)
        print(f"   (Critique: {critique[:100]}...)") # Preview the critique
        
        # 3. Refine (only if errors were found, but for now we always refine to be safe)
        final_answer = step_3_refine(user_input, draft, critique)
        
        print("\n" + "="*40)
        print("📢 FINAL REFINED ANSWER:")
        print("="*40)
        print(final_answer)
        print("\n")