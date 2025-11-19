from dotenv import load_dotenv
import os

load_dotenv()

def main():
    print(os.environ.get("GOOGLE_API_KEY"))
    print("Hello from learn-langchain!")


if __name__ == "__main__":
    main()
