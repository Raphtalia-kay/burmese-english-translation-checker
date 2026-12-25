from typing import TypedDict
from langgraph.graph import StateGraph, START, END

from translator import translator
from checker import checker

MAX_TRIES = 3

# Step 1: the State (the box of data every node can read)
class State(TypedDict):
    burmese: str
    english: str
    verdict: str
    reason: str
    tries: int


# Step 3: the nodes
def translate_node(state: State) -> dict:
    feedback = ""
    if state["tries"] > 0:  # this is a retry: tell the translator what was wrong
        feedback = (
            f"Your last translation was: {state['english']}\n"
            f"A checker said it is not good: {state['reason']}\n"
            "Please write a better translation."
        )
    english = translator.invoke({"burmese": state["burmese"], "feedback": feedback})
    return {"english": english, "tries": state["tries"] + 1}


def check_node(state: State) -> dict:
    result = checker.invoke({"burmese": state["burmese"], "english": state["english"]})
    return {"verdict": result.verdict, "reason": result.reason}


# Step 4: the decision (where to go after "check")
def decide(state: State) -> str:
    if state["verdict"] == "good" or state["tries"] >= MAX_TRIES:
        return END
    return "translate"


# Step 5: build the graph
builder = StateGraph(State)
builder.add_node("translate", translate_node)
builder.add_node("check", check_node)
builder.add_edge(START, "translate")
builder.add_edge("translate", "check")
builder.add_conditional_edges("check", decide, ["translate", END])
graph = builder.compile()


if __name__ == "__main__":
    text = input("Burmese: ")
    final = graph.invoke({"burmese": text, "tries": 0})

    print("English:", final["english"])
    print(f"(tries: {final['tries']})")
    if final["verdict"] != "good":
        print("⚠️ Warning: the checker is still not happy:", final["reason"])
