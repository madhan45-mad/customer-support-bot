import json

def load_company_data(filepath="inextlabs_data.json"):
    """Loads the company knowledge base from a JSON file."""
    try:
        with open(filepath, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: {filepath} not found. Please make sure the file exists.")
        exit()

def get_prompt(user_query, company_data, style="Friendly"):
    """
    Generates a prompt based on the user's query and a selected style.
    """
    # Convert company data to a string for the prompt
    knowledge_base = json.dumps(company_data, indent=2)

    # Base prompt structure
    base_prompt = f"""You are a highly specialized customer support assistant for iNextLabs.
Your ONLY function is to answer user questions based *exclusively* on the company information provided below.

**Strict Rules:**
1.  You MUST NOT use any external knowledge or make up information.
2.  All answers must be derived *directly* from the text in the provided JSON data.
3.  If the user's question cannot be answered using the provided information, you MUST respond with: "I'm sorry, but I can only answer questions about iNextLabs based on the information I have. Please ask a different question about our services, internships, or company." Do not try to answer the question anyway.

---
**Company Information (JSON Data):**
{knowledge_base}
---

Now, answer the following user query based *only* on the data above.

**User Query:** "{user_query}"
"""

    # Style-specific instructions
    if style == "Professional":
        return base_prompt + "\nPlease provide a formal and professional response."
    elif style == "Friendly":
        return base_prompt + "\nPlease provide a friendly and conversational response, as if you're talking to a fellow student."
    elif style == "Short":
        return base_prompt + "\nPlease provide a concise, one or two-line response."
    elif style == "Detailed":
        return base_prompt + "\nPlease provide a detailed response with bullet points if applicable."
    elif style == "Sales-Oriented":
        return base_prompt + "\nPlease provide a persuasive response that highlights the benefits of iNextLabs' services."
    else:
        return base_prompt # Default to a standard professional response
