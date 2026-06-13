from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Welcome to Banking User Service"

@app.route('/users')
def users():
    return "Users API Running"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
