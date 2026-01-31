from decision_engine import make_decision

def main():
    print("\n🤖 AI Decision Support System")
    print("-" * 40)

    problem = input("Describe the problem:\n")

    options = []
    print("\nEnter options (type 'done' to finish):")
    while True:
        opt = input("> ")
        if opt.lower() == "done":
            break
        options.append(opt)

    constraints = input("\nEnter constraints:\n")
    goals = input("\nEnter goals:\n")

    print("\n🧠 Analyzing decision...\n")

    result = make_decision(problem, options, constraints, goals)
    print(result)

if __name__ == "__main__":
    main()
