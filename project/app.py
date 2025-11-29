# Minimal CLI app for demonstration
from project.main_agent import run_agent

def cli():
    print("Food Waste Reduction Advisor - CLI demo")
    while True:
        try:
            msg = input("You: ")
            if msg.strip().lower() in ("exit","quit"):
                break
            resp = run_agent(msg)
            print("Agent:", resp)
        except KeyboardInterrupt:
            break

if __name__ == "__main__":
    cli()
