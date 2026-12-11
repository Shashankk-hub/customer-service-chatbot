import re


INTENTS = [
    {
        "name": "greeting",
        "patterns": (r"\b(hi|hello|hey|good morning|good evening)\b",),
        "responses": [
            "Hello! How can I help you today?",
            "Hi there! What can I assist you with?",
        ],
    },
    {
        "name": "hours",
        "patterns": (r"\b(hours|opening|open|closing|close|timing|when)\b",),
        "responses": [
            "Our support team is available Monday to Friday, 9 AM to 6 PM.",
        ],
    },
    {
        "name": "order_status",
        "patterns": (r"\b(order|tracking|track|shipment|delivery|parcel)\b",),
        "responses": [
            "Please share your order or tracking number, and I will help you check its status.",
        ],
    },
    {
        "name": "refund",
        "patterns": (r"\b(refund|return|money back|cancellation|cancel)\b",),
        "responses": [
            "Refunds are usually processed within 5-7 business days after approval. You can start a return from your account's Orders section.",
        ],
    },
    {
        "name": "payment",
        "patterns": (r"\b(payment|pay|card|credit|debit|charged|billing)\b",),
        "responses": [
            "For payment issues, please check that the card details and billing address are correct. You can also try another supported payment method.",
        ],
    },
    {
        "name": "contact",
        "patterns": (r"\b(contact|phone|email|human|agent|representative|support)\b",),
        "responses": [
            "You can reach our support team at support@example.com or call +1-800-555-0123.",
        ],
    },
    {
        "name": "goodbye",
        "patterns": (r"\b(bye|goodbye|see you|thanks|thank you)\b",),
        "responses": [
            "You're welcome! Have a great day.",
            "Thanks for chatting with us. Goodbye!",
        ],
    },
]

FALLBACK = (
    "I'm not sure I understood that. Please ask about order status, "
    "refunds, payments, support hours, or contacting our team."
)


def get_response(message: str) -> str:
    text = message.lower().strip()
    if not text:
        return "Please type a message and I will help you."

    for intent in INTENTS:
        if any(re.search(pattern, text) for pattern in intent["patterns"]):
            return intent["responses"][0]

    return FALLBACK
