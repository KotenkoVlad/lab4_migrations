import os

from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.environ["DATABASE_URL"]
# Друга база (для етапу 4), необов'язкова
TARGET_DATABASE_URL = os.getenv("TARGET_DATABASE_URL")
