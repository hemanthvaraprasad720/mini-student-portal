from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/chat", methods=["POST"])
def chat():
    user_msg = request.json.get("message", "").lower()

    if "register" in user_msg:
        reply = "You can register using the signup form on the homepage."
    elif "login" in user_msg:
        reply = "Enter your username and password on the login page."
    elif "marks" in user_msg:
        reply = "Currently, marks data is fetched from the student database."
    else:
        reply = "Hi! I'm your Student Assistant Bot. Ask me about registration, login, or marks."

    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)