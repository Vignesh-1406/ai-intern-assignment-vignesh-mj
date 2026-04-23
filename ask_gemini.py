import os
import sys
import google.genai as genai


def get_api_key() -> str:
    api_key = os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError(
            "Missing environment variable GOOGLE_API_KEY"
            "Set it before running the script"
        )
    return api_key


def get_user_question() -> str:
    question = input("Enter your question for Gemini: ").strip()
    if not question:
        raise ValueError("Please enter a valid question before pressing Enter")
    return question


def ask_gemini(api_key: str, question: str) -> str:
    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=question
    )
    return response.text


def main() -> None:
    try:
        api_key = get_api_key()
        question = get_user_question()
        answer = ask_gemini(api_key, question)

        print("\nGemini's answer:\n")
        print(answer)

    except ValueError as error:
        print(f"Input error: {error}")
        sys.exit(1)
    except Exception as error:
        print("An error occurred while calling Gemini")
        print(error)
        sys.exit(1)


if __name__ == "__main__":
    main()
