from flask import Flask
app = Flask(__name__)
@app.route("/")
def hello():
    return "Hello World!"
@app.route("/")
def home():
    with open("Aurik.html") as f:
        return f.read()
    
# <a href="/about" >
#    about me
# </a>
@app.route("/world")
def about():
    with open("world cup predictions.html") as f:
        return f.read()
    
if __name__ == "_main_":
    app.run(debug = True, host = "127.0.0.1", port = 5500)