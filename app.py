from flask import Flask, render_template, request, jsonify, send_file
import csv

from chatbot import get_ai_response
from database import (
    init_db,
    save_chat,
    get_all_chats,
    get_all_chats_for_export
)

app = Flask(__name__)

init_db()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    user_message = request.json["message"]

    bot_response = get_ai_response(user_message)

    save_chat(user_message, bot_response)

    return jsonify({
        "response": bot_response
    })


@app.route("/admin")
def admin():

    chats = get_all_chats()

    return render_template(
        "admin.html",
        chats=chats,
        total=len(chats)
    )


@app.route("/admin/export")
def export_csv():

    chats = get_all_chats_for_export()

    filename = "chat_logs.csv"

    with open(filename, "w", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        writer.writerow([
            "User Message",
            "Bot Response",
            "Timestamp"
        ])

        writer.writerows(chats)

    return send_file(
        filename,
        as_attachment=True
    )


if __name__ == "__main__":
    app.run(debug=True)