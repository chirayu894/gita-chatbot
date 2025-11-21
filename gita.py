import os
from dotenv import load_dotenv
import google.generativeai as genai

# --- SETUP & CORE (Same as before) ---
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("Error: API Key not found. Please check your .env file.")
else:
    genai.configure(api_key=api_key)
    # Configure GITA's personality
    gita_instruction = """
    You are GITA, an advanced AI assistant with vast knowledge.
    You are helpful, precise, and polite.
    When asked technical questions, you provide clear, step-by-step DevOps solutions.
    """

    model = genai.GenerativeModel(
    'gemini-2.5-flash',
    system_instruction=gita_instruction
    )
    chat_session = model.start_chat(history=[])

    print("------------------------------------------------")
    print("🤖 GITA is online. (Type 'quit' or 'exit' to stop)")
    print("------------------------------------------------")

    # --- THE LOOP ---
    while True:
        # 1. Get input from the user
        user_input = input("You: ")

        # 2. Check for exit keywords to break the loop
        if user_input.lower() in ['quit', 'exit']:
            print("GITA: Goodbye! 👋")
            break # This kills the loop

        try:
            # 3. Send the message to the Brain
            response = chat_session.send_message(user_input)

            # 4. Print the Brain's answer
            print(f"GITA: {response.text}")
            print("-" * 20) # A separator line for readability

        except Exception as e:
            print(f"An error occurred: {e}")