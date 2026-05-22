def finance_chatbot(user_input):
    user_input = user_input.lower().strip()

    if not user_input:
        return "Please enter a valid request."

    security_keywords = ["lost card", "fraud", "stolen", "card stolen", "scam"]
    for word in security_keywords:
        if word in user_input:
            return (
                "⚠️ SECURITY ALERT ⚠️\n"
                "For your safety, your card has been temporarily blocked.\n"
                "Please contact customer support immediately."
            )

    if "balance" in user_input or "account balance" in user_input:
        balance = 25000
        return f"Your current account balance is KES {balance:,}."

    if (
            "last transaction" in user_input
            or "recent transaction" in user_input
            or "transactions" in user_input
    ):
        return "Your last transaction was a debit of KES 1,200 for groceries."

    if "pay" in user_input:
        if "electricity" in user_input:
            return "Electricity bill selected. Please confirm payment."
        elif "water" in user_input:
            return "Water bill selected. Please confirm payment."
        elif "internet" in user_input:
            return "Internet bill selected. Please confirm payment."
        else:
            return "Which bill would you like to pay? Electricity, water, or internet?"

    return (
        "I can help with:\n"
        "- Account balance\n"
        "- Recent transactions\n"
        "- Bill payments\n"
        "- Card security issues\n"
        "Please choose one."
    )


print("Finance Bot: Hello! How can I help you today?")

while True:
    user = input("You: ")

    if user.lower().strip() in ["exit", "quit", "bye"]:
        print("Finance Bot: Goodbye! 👋")
        break

    response = finance_chatbot(user)
    print("Finance Bot:", response)