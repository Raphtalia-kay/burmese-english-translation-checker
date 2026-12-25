from typing import Literal
from pydantic import BaseModel, Field
from langchain_core.prompts import ChatPromptTemplate

from llm import llm  # the same Gemini model, made in llm.py


# 1. The shape of the answer we want back
class CheckResult(BaseModel):
    verdict: Literal["good", "not good"] = Field(
        description="'good' if the translation is correct and natural"
    )
    reason: str = Field(description="Short reason. If not good, say what to fix.")


# 2. The prompt, with two blanks
prompt = ChatPromptTemplate.from_messages([
    ("system",
     "You check Burmese-to-English translations. Look for: wrong meaning, "
     "missing words, and unnatural English."),
    ("human", "Burmese: {burmese}\nEnglish: {english}"),
])

# 3. The chain: the model must answer in the CheckResult shape
checker = prompt | llm.with_structured_output(CheckResult)


if __name__ == "__main__":
    burmese = input("Burmese: ")
    english = input("English: ")
    result = checker.invoke({"burmese": burmese, "english": english})
    print("Verdict:", result.verdict)
    print("Reason:", result.reason)
