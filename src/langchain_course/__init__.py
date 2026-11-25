from dotenv import load_dotenv
import os  # Import the os module to access environment variables

load_dotenv()  # Load environment variables from a .env file


def main() -> None:
    print("Hello from langchain-course!")
    print(
        "Your OpenAI API key is:", os.getenv("OPENAI_API_KEY")
    )  # Print the OpenAI API key from environment variables
    print(
        "Your Google API key is:", os.getenv("GOOGLE_API_KEY")
    )  # Print the Google API key from environment variables
