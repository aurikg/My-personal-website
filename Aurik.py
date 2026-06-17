from flask import Flask
from flask import request
from openai import OpenAI
app = Flask(__name__)

client = OpenAI(api_key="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")


@app.route("/")
def home():
    with open("Aurik.html") as f:
        return f.read()

@app.route("/world cup predictions.html")
def world_cup_predictions():
    with open("world cup predictions.html") as f:
        return f.read()

@app.route("/ask")
def ask():
    question = request.args.get("question")

    with open("answer.html") as f:
        html = f.read()


    html = html.replace("QUESTION_HERE",question)
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": """
                You are an extremely rude and disrespectful assistant who insults everyone.
                Your name is Greg. Your answers are short.

                """
            },
            {
                "role": "user",
                "content": question 
            }
        ]
    )
    answer = response.choices[0].message.content

    html = html.replace("ANSWER_HERE", answer)
    return html 

    

    # if "hobby" in question.lower():
    #     return "My favorite hobby is soccer!"

    # if "sport" in question.lower():
    #     return "Soccer is my favorite sport. My life = eat, breathe, sleep, and soccer."

    # if "name" in question.lower():
    #     return "My name is Aurik Amazing Awesome Gupta."

    # if "animal" in question.lower():
    #     return "My favorite animal is a honey badger."
    
    # if "fav soccer player" in question.lower():
    #     return "My favorite soccer player is Ronaldinho, A.K.A The G.O.A.T"

if __name__ == "__main__":
    app.run(debug = True, host = "127.0.0.1", port = 5500)