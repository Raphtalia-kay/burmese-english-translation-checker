from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from llm import llm  # 1. The model, made in llm.py

# 2. The prompt (our instructions, with a {burmese} blank to fill in)
prompt = ChatPromptTemplate.from_messages([
    ("system",
     "You translate Burmese daily messages into natural English. "
     "Keep the full meaning. Reply with the English translation only."),
    ("human", "{burmese}\n\n{feedback}"),  # feedback is "" on the first try
])

# 3. The chain: prompt -> model -> plain text
translator = prompt | llm | StrOutputParser()


if __name__ == "__main__":
    text = input("Burmese: ")
    english = translator.invoke({"burmese": text, "feedback": ""})
    print("English:", english)
