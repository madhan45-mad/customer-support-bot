import json
import os
import google.generativeai as genai
from dotenv import load_dotenv
from prompt_utils import load_company_data, get_prompt

# --- Configuration ---
load_dotenv()
# Add your Google Gemini API key here
API_KEY = os.getenv("GEMINI_API_KEY")

# --- Load Company Knowledge Base ---
company_data = load_company_data()

# --- Initialize Gemini API ---
try:
    genai.configure(api_key=API_KEY)
    model = genai.GenerativeModel('gemini-flash-latest')
except Exception as e:
    print(f"Error initializing Gemini API: {e}")
    print("Please ensure your API key is correct and you have the necessary permissions.")
    exit()

# --- Main Chatbot Loop ---
def main():
    """
    The main function to run the chatbot.
    """
    print("Welcome to the iNextLabs Customer Support Bot!")
    print("You can ask questions about our company, services, or internships.")
    print("Type 'exit' to quit.")

    # Let the user choose a prompt style
    print("\nChoose a response style:")
    styles = ["Professional", "Friendly", "Short", "Detailed", "Sales-Oriented"]
    for i, s in enumerate(styles, 1):
        print(f"{i}. {s}")

    try:
        choice = int(input("Enter the number for your desired style: "))
        if 1 <= choice <= len(styles):
            selected_style = styles[choice - 1]
        else:
            selected_style = "Friendly" # Default style
    except ValueError:
        selected_style = "Friendly" # Default style

    print(f"\nUsing '{selected_style}' response style.")

    while True:
        user_query = input("\nYour question: ")
        if user_query.lower() == 'exit':
            break

        # Generate the prompt
        prompt = get_prompt(user_query, company_data, style=selected_style)

        try:
            # Get the response from the Gemini model
            response = model.generate_content(prompt)
            print("\n--- iNextLabs Support ---")
            print(response.text)
            print("-------------------------")
        except Exception as e:
            print(f"\nAn error occurred: {e}")
            print("Could not retrieve a response. Please check your API key and connection.")

if __name__ == "__main__":
    main()
