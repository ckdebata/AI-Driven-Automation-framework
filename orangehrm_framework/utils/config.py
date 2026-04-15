import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL=os.getenv("BASE_URL")
ORANGE_USERNAME=os.getenv("ORANGE_USERNAME")
ORANGE_PASSWORD=os.getenv("ORANGE_PASSWORD")