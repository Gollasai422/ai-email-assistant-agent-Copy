from agent import EmailAssistantAgent

assistant = EmailAssistantAgent()

try:
    print("\n--- EMAIL GENERATION TEST ---")
    email = assistant.generate_email(
        "Write a short email requesting leave tomorrow because I am unwell."
    )
    print(email)

    print("\n--- EMAIL CATEGORIZATION TEST ---")
    category = assistant.categorize_email(
        "The project meeting has been moved to 3 PM. "
        "Please review the agenda before attending."
    )
    print("Category:", category)

    print("\n--- ALL TESTS COMPLETED ---")

except Exception as error:
    print("Test failed:", error)
