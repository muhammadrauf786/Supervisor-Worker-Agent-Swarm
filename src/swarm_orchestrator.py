import argparse
import json
import os
import sys
import concurrent.futures

try:
    import openai
except ImportError:
    openai = None

def get_llm_response(system_prompt: str, user_prompt: str, max_tokens: int = 500) -> str:
    if not openai:
        return f"[Mocked LLM Response for: {system_prompt[:30]}...]"
        
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return f"[Mocked LLM Response - No API Key]"

    openai.api_key = api_key
    
    try:
        completion = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            max_tokens=max_tokens
        )
        return completion.choices[0].message.content.strip()
    except Exception as e:
        return f"AI Error: {str(e)}"

def supervisor_agent(prompt: str) -> list:
    system_prompt = """You are the Supervisor Agent of a software development swarm.
Break down the user's complex request into exactly 3 distinct tasks assigned to 3 different workers:
1. Coder (writes the code)
2. Tester (writes the tests)
3. Reviewer (reviews the plan)

Output ONLY a valid JSON array of objects. Each object must have "worker" and "task" keys.
Example: [{"worker": "Coder", "task": "Write the python script"}, ...]
"""
    
    response = get_llm_response(system_prompt, prompt, max_tokens=300)
    
    if response.startswith("```json"):
        response = response[7:]
    if response.endswith("```"):
        response = response[:-3]
        
    try:
        tasks = json.loads(response.strip())
        return tasks
    except:
        # Fallback if LLM fails parsing
        return [
            {"worker": "Coder", "task": f"Write code for: {prompt}"},
            {"worker": "Tester", "task": f"Write tests for: {prompt}"},
            {"worker": "Reviewer", "task": f"Review the requirements: {prompt}"}
        ]

def worker_agent(worker_role: str, task: str) -> str:
    print(f"  -> [Worker: {worker_role}] starting task: {task[:50]}...")
    system_prompt = f"You are the {worker_role} in an AI swarm. Complete the task assigned to you accurately and concisely."
    result = get_llm_response(system_prompt, task, max_tokens=300)
    print(f"  <- [Worker: {worker_role}] completed task.")
    return result

def main():
    parser = argparse.ArgumentParser(description="Hierarchical Agent Swarm")
    parser.add_argument("--prompt", type=str, required=True, help="The complex goal for the swarm")
    args = parser.parse_args()

    print("==================================================")
    print("           SUPERVISOR & WORKER SWARM")
    print("==================================================")
    print(f"[*] Goal: {args.prompt}\n")
    
    print("[*] Supervisor is decomposing the goal into tasks...")
    tasks = supervisor_agent(args.prompt)
    
    print("[*] Task Breakdown:")
    for t in tasks:
        print(f"    - {t.get('worker')}: {t.get('task')}")
        
    print("\n[*] Dispatching tasks to Workers in parallel...")
    results = {}
    
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as executor:
        future_to_worker = {
            executor.submit(worker_agent, t["worker"], t["task"]): t["worker"] 
            for t in tasks
        }
        
        for future in concurrent.futures.as_completed(future_to_worker):
            worker = future_to_worker[future]
            try:
                data = future.result()
                results[worker] = data
            except Exception as exc:
                results[worker] = f"Error: {exc}"
                
    print("\n==================================================")
    print("               FINAL AGGREGATED REPORT")
    print("==================================================")
    for worker, output in results.items():
        print(f"\n--- {worker} Output ---")
        print(output)

if __name__ == "__main__":
    main()
