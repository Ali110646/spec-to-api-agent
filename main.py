import json
import sys
from chains.orchestrator import SpecToAPIOrchestrator


def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py \"Your feature specification\"")
        return

    specification = sys.argv[1]

    orchestrator = SpecToAPIOrchestrator()
    result = orchestrator.run(specification)

    print("\n===== FINAL STRUCTURED OUTPUT =====\n")
    print(json.dumps(result, indent=4))


if __name__ == "__main__":
    main()
