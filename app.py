from flask import Flask
import threading
import time
import smtplib

app = Flask(__name__)

last_checked_line = 0

def send_email(message):
    sender = "yourgmail@gmail.com"
    receiver = "yourgmail@gmail.com"
    password = "your_app_password"

    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(sender, password)

    msg = f"Subject: Log Alert\n\n{message}"
    server.sendmail(sender, receiver, msg)
    server.quit()

def monitor_logs():
    global last_checked_line

    while True:
        with open("app.log", "r") as file:
            lines = file.readlines()

        new_lines = lines[last_checked_line:]

        for line in new_lines:
            if "ERROR" in line or "FAILED" in line:
                print("ALERT:", line.strip())
                send_email(line.strip())

        last_checked_line = len(lines)
        time.sleep(10)

@app.route("/")
def home():
    return "Log Monitor Running!"

if __name__ == "__main__":
    t = threading.Thread(target=monitor_logs)
    t.start()
    app.run(host="0.0.0.0", port=5000)