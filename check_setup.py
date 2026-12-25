import os
from dotenv import load_dotenv

load_dotenv()                          # reads the .env file
key = os.getenv("GOOGLE_API_KEY")      # gets the key
print("Key found!" if key else "Key NOT found.")  # never print the key itself