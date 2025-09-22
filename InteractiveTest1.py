from flask import Flask # type: ignore
app = Flask(__name__)
@app.route('/')
def hello_world():
    return 'Hello, World!'
if __name__ == '__main__':
    app.run(debug=True)
# To run the application, save this code in a file named InteractiveTest1.py