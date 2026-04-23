# Gemini Question Assistant

A beginner-friendly Python project that asks a user for a question, sends it to the Google Gemini API using the official Google GenAI Python SDK, and prints the generated response back to the console.

## What this script does

- Reads a question from the user in the terminal.
- Sends that question to the Google Gemini API.
- Prints the generated answer back to the console.

## Which LLM API is used and why

This project uses the Google Gemini API because it offers a free tier access path, an official Python SDK for easy integration, and a modern generative AI model suitable for a beginner-friendly internship sample. The script uses the `google-genai` package, the current official SDK.

## Why this project

This project is designed for an AI internship assignment because it demonstrates:
- clear and readable Python structure,
- safe handling of API keys through environment variables,
- basic input validation,
- error handling for API failures,
- a simple console-based user experience.

## Why Gemini API

Google Gemini is chosen because it is a modern generative AI model from Google and the official SDK makes it easy to interact with the API in Python. The project uses the free tier flow so it can run locally with a valid API key.

## Prerequisites

- Python 3.9 or newer
- Internet access to reach the Google Gemini API
- A Google Cloud API key with access to the Gemini / Generative AI service

## Setup instructions

1. Open your terminal or PowerShell.

2. Navigate to the project folder.

3. Create and activate a Python virtual environment (recommended):

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

4. Install the required library:

```powershell
pip install -r requirements.txt
```

5. Set the `GOOGLE_API_KEY` environment variable:

- On Windows PowerShell:

```powershell
$env:GOOGLE_API_KEY = "YOUR_API_KEY_HERE"
```

- On macOS/Linux:

```bash
export GOOGLE_API_KEY="YOUR_API_KEY_HERE"
```

Replace `YOUR_API_KEY_HERE` with your actual Google API key.

## Running the script

Run the script from the project folder:

```powershell
python ask_gemini.py
```

You will be prompted to enter a question. The script sends the question to Gemini and prints the response.

## Example input/output

Example console interaction:

```text
Enter your question for Gemini: What is a good morning routine for a student?

Gemini's answer:
A good morning routine for a student can include waking up at a consistent time, drinking water, reviewing a short study plan, and taking a brief walk or stretch. This helps improve focus and energy for the day.
```

## Notes

- If `GOOGLE_API_KEY` is not set, the script will display a helpful error.
- If the Gemini API returns an error or an unsupported response format, the script will explain the failure and exit.

## Project files

- `ask_gemini.py` — main script with clear comments and input/output flow
- `requirements.txt` — Python dependency list
- `README.md` — instructions and project overview
