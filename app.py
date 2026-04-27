import os
import json

# OPTIONAL: Uncomment if using OpenAI later
# from openai import OpenAI
# from dotenv import load_dotenv
# load_dotenv()
# client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


# 🔥 Rule-based fallback classifier (works now)
def classify_message_rule_based(message):
    message = message.lower()

    if "payment" in message or "deducted" in message:
        return {"category": "Billing", "priority": "High"}

    elif "crash" in message or "error" in message or "login" in message:
        return {"category": "Technical Issue", "priority": "High"}

    elif "email" in message or "account" in message:
        return {"category": "Account", "priority": "Medium"}

    else:
        return {"category": "General Inquiry", "priority": "Low"}


# 🤖 OpenAI classifier (optional)
def classify_message_openai(message):
    prompt = f"""
You are a support ticket classifier.

Classify the given message into:
- Category: Billing, Technical Issue, Account, General Inquiry
- Priority: High, Medium, Low

Return ONLY JSON:
{{
 "category": "",
 "priority": ""
}}

Message: "{message}"
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    result = response.choices[0].message.content.strip()
    return json.loads(result)


# 🔄 Main classifier (hybrid approach)
def classify_message(message):
    try:
        # 👉 Try OpenAI (enable later)
        # return classify_message_openai(message)

        # 👉 Currently using rule-based
        return classify_message_rule_based(message)

    except Exception as e:
        # 🔥 Fallback if API fails
        return classify_message_rule_based(message)


def process_messages(messages):
    results = []

    for msg in messages:
        res = classify_message(msg)

        results.append({
            "message": msg,
            "category": res["category"],
            "priority": res["priority"]
        })

    return results


if __name__ == "__main__":
    messages = [
        "My payment got deducted but service is not activated",
        "App crashes every time I login",
        "How to change my email address?",
        "Just checking your services"
    ]

    output = process_messages(messages)

    print(json.dumps(output, indent=2))