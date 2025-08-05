from flask import Flask, render_template, request
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def home():
    ip = request.remote_addr
    user_agent = request.headers.get('User-Agent')
    time = datetime.now()

    with open("logs.txt", "a") as f:
        f.write(f"Time: {time} | IP: {ip} | Device: {user_agent}\n")

    return render_template("index.html")

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
