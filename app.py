from graph import build_graph

def main():
    graph = build_graph()

    user_input = input("Enter input: ")

    result = graph.invoke(
        {
            "user_input": user_input,
            "intent": None,
            "response": None,
            "thoughts": []
        }
    )

    print("\n===== OUTPUT =====")
    print("Intent   :", result["intent"])
    print("Response :", result["response"])
    print("\nThoughts:")
    for t in result["thoughts"]:
        print(" -", t)


if __name__ == "__main__":
    main()
