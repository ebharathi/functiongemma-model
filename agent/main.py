from agent import run_agent

print("Enter 'exit' to quit.")

while True:
    q = input("\nYou: ").strip()
    if q.lower() in {"exit", "quit"}:
        break

    answer = run_agent(q)
    print("Assistant:", answer)
