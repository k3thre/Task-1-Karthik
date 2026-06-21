def rule_based_chatbot():
    # 3. KNOWLEDGE BASE: Dictionary with 5+ intents (O(1) Constant Time Lookup)
    responses = {
        "hello": "Hi there! Welcome to DecodeLabs. How can I assist your engineering track today?",
        "hi": "Greetings! Ready to build some logic engines?",
        "help": "I can assist you with understanding Project 1 specifications, tools, or basic troubleshooting.",
        "status": "System is stable. Operating entirely on deterministic logic guardrails.",
        "project 1": "Project 1 is the Rule-Based Chatbot! Complete this to unlock next week's assignments.",
        "bye": "Goodbye! Keep grinding and sharpening that logic."
    }
    
    print("--- DecodeLabs Rule-Based AI Engine Initialized ---")
    print("Type 'exit' at any time to terminate the cycle.\n")
    
    # 1. INPUT LOOP: Continuous 'while' cycle
    while True:
        # Accept raw user feed
        raw_input = input("You: ")
        
        # 2. SANITIZATION: Handle case variations & unexpected whitespace
        clean_input = raw_input.lower().strip()
        
        # 4. EXIT STRATEGY: Clean break kill-command
        if clean_input == 'exit':
            print("Chatbot: Terminating session securely. Goodbye!")
            break
            
        # 5. FALLBACK: Atomic operation matching intent or returning default response
        reply = responses.get(clean_input, "Chatbot: I do not understand that specific command yet. My rules are currently rigid.")
        
        # OUTPUT: Feedback loop execution
        print(f"{reply}\n")

# Run the program
if __name__ == "__main__":
    rule_based_chatbot()
    