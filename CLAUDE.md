# Burmese-English Translator

## Project
A Burmese-English translator that checks its own work.

## How it works
1. I type a Burmese daily message.
2. The translator (AI) changes it to English.
3. The checker (AI) compares both texts. It looks for wrong meaning,
   missing words, and unnatural English. It returns "good" or
   "not good" with a reason.
4. If it is not good, the reason goes back to the translator, and it
   tries again. Stop after 3 translations in total.
5. Show the final English text. If it is still not good after 3 tries,
   show the last one with a warning.

## Tools
- Python, LangChain, and LangGraph
- Gemini API, model "gemini-3.5-flash-lite" (free tier)
  ("gemini-3.5-flash" was too busy (503) on 2026-12-23; switch back later
  if wanted. "gemini-2.5-flash" is not available to new users.)
- Keep the API key in a .env file. Add .env to .gitignore.
  Never ask me to paste my key in this chat.

## Build order
1. Setup
2. Translator (LangChain)
3. Checker (LangChain structured output)
4. "Try again" loop (LangGraph state, nodes, conditional edge)
5. Test with my 10 Burmese sentences and my own translations

Later, only if I ask: English to Burmese, styles, saved words,
FastAPI, web page.

## About me
I am a beginner in LangChain and LangGraph. I have only read about
them. My main goal is to learn, not only to finish.

## How to help me
- Use very easy, simple English.
- Build one part at a time. Stop after each part and wait for me.
- Keep the code short and simple. Explain the important lines.
- For the LangGraph loop, give me hints first and let me write it.
  Show the full code only if I ask.
- After each part, tell me how to run it and ask me 2 short questions
  to check that I understand.
- Check the current official docs if you are not sure about the code.
