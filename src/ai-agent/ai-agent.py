import os
import requests
from flask import Flask, request

app = Flask(__name__)

HISTORY_API_ADDR = os.environ.get("HISTORY_API_ADDR")

@app.route("/api/ai-agent", methods=['POST'])
def ai_agent():
    """
    Handles requests to the AI agent.
    """
    # Get the user's query and account ID from the request.
    # The frontend will need to send this information.
    # We'll assume the frontend sends a JSON payload with "query" and "accountId".
    data = request.get_json()
    user_query = data.get("query")
    account_id = data.get("accountId")
    auth_token = request.headers.get('Authorization')


    if not user_query or not account_id:
        return "Missing 'query' or 'accountId' in request", 400

    # Call the transaction-history service to get the account history.
    try:
        url = f"http://{HISTORY_API_ADDR}/transactions/{account_id}"
        headers = {'Authorization': auth_token}
        response = requests.get(url, headers=headers)
        response.raise_for_status()  # Raise an exception for bad status codes
        transactions = response.json()
    except requests.exceptions.RequestException as e:
        return f"Error calling transaction-history service: {e}", 500

    # Mocked AI service: For now, just format the transactions as a string.
    # In a real implementation, you would call a real AI service here.
    ai_response = f"Based on your transaction history, here's what I found about '{user_query}':\n"
    for t in transactions:
        ai_response += f"- {t['timestamp']}: {t['amount']} from {t['fromAccountNum']} to {t['toAccountNum']}\n"


    return ai_response

@app.route("/")
def index():
    return "Welcome to the AI Agent!"

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=int(os.environ.get('PORT', 8080)))
