import os

from dotenv import load_dotenv

load_dotenv()


def main():
    api_key = os.getenv("OPENAI_API_KEY")
    print(f"API Key: {api_key}")


if __name__ == "__main__":
    main()
