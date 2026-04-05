import time
from agents import Researcher, Evaluator, Synthesizer

try:
    from memory import Memory
    memory = Memory()
except:
    class SimpleMemory:
        def load(self, key): return "None"
        def save(self, key, value): pass
    memory = SimpleMemory()

def main():
    task = "Research latest AI Jobs and recommend 5 "
    print(f"Starting Project: {task}\n")

    print("--- Cycle 1 ---")

    # STEP 1: RESEARCH
    context_data = memory.load("previous_critique")
    research_result = Researcher.execute(task, context=context_data)
    memory.save("research", research_result)
    
    # CHANGED: Printing full output instead of limiting to [:200]
    print(f"\n[Researcher Output]:\n{research_result}\n") 

    print("Waiting 30 seconds to respect rate limits...")
    time.sleep(30)

    # STEP 2: EVALUATE
    critique = Evaluator.execute(task, context=research_result)
    
    # CHANGED: Printing full output
    print(f"\n[Evaluator Output]:\n{critique}\n")

    print("Waiting 30 seconds to respect rate limits...")
    time.sleep(30)

    # STEP 3: SYNTHESIZE
    final_context = f"Research Data: {research_result}\nCritique: {critique}"
    final_report = Synthesizer.execute(task, context=final_context)
    
    print(f"\n--- Final Report ---\n{final_report}")

    # NEW: Save the final report to a file
    with open("final_report.md", "w") as f:
        f.write(final_report)
    print("\n[Success] Report saved to 'final_report.md'")

if __name__ == "__main__":
    main()