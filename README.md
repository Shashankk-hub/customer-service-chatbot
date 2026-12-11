# Customer Service Chatbot

A lightweight rule-based customer service chatbot built with Python and a browser interface.

It can answer basic questions about:

- Order status and tracking
- Refunds and cancellations
- Payments and billing
- Support hours
- Contacting a support representative

## Run locally

Requires Python 3.8 or newer.

```bash
python3 app.py
```

Open <http://127.0.0.1:8000> in your browser.

## Run tests

```bash
python3 -m unittest -v
```

## Project structure

- `app.py` - HTTP web server and browser chat interface
- `chatbot.py` - Rule-based intent matching and responses
- `test_chatbot.py` - Unit tests
