from flask import Flask, jsonify
import os
import socket

app = Flask(__name__)

@app.route('/')
def hello():
    hostname = socket.gethostname()
    message = os.getenv('APP_MESSAGE', 'Hello from the default message!')
    return f"Hello! NEW I am running on host: {hostname}. Message: {message}\n"

@app.route('/secret')
def secret():
    password = os.getenv('APP_PASSWORD', 'No password set')
    return f"The secret password is: {password}\n"

@app.route('/data')
def data():
    data_path = '/data/message.txt'
    if os.path.exists(data_path):
        with open(data_path, 'r') as f:
            content = f.read()
        return f"Data from file: {content}\n"
    else:
        return "No data file found at /data/message.txt\n"

@app.route('/write/<text>')
def write_data(text):
    data_path = '/data/message.txt'
    os.makedirs(os.path.dirname(data_path), exist_ok=True)
    with open(data_path, 'w') as f:
        f.write(text)
    return f"Wrote '{text}' to /data/message.txt\n"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
