import json
import requests
import os
from dotenv import load_dotenv
from prompt_utils import load_company_data, get_prompt

# --- Configuration ---
load_dotenv()
# Add your OpenRouter API key here
API_KEY = os.getenv("OPENROUTER_API_KEY")
API_URL = "https://openrouter.ai/api/v1/chat/completions"

# --- Load Company Knowledge Base ---
company_data = load_company_data()

# --- Main Chatbot Loop ---
def main():
    """
    The main function to run the chatbot.
    """
    print("Welcome to the iNextLabs Customer Support Bot (OpenRouter)!")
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
            # Get the response from the OpenRouter model
            response = requests.post(
                url=API_URL,
                headers={
                    "Authorization": f"Bearer {API_KEY}",
                },
                json={
                    "model": "google/gemini-pro", # You can change the model here
                    "messages": [
                        {"role": "user", "content": prompt}
                    ]
                }
            )
            response.raise_for_status() # Raise an exception for bad status codes
            result = response.json()
            
            print("\n--- iNextLabs Support ---")
            print(result['choices'][0]['message']['content'])
            print("-------------------------")

        except requests.exceptions.RequestException as e:
            print(f"\nAn error occurred: {e}")
            print("Could not retrieve a response. Please check your API key and connection.")
        except (KeyError, IndexError) as e:
            print(f"\nAn error occurred while parsing the response: {e}")
            print("The response from the API was not in the expected format.")


if __name__ == "__main__":
    main()
