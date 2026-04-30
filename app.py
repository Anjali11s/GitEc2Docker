# a) basic flask app -> b) contanerize it ->
#  c) automate the build (using git) ->
#  d) deploy to cloud (AWS EC2)
# adding this comment to check jenkins automation
from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return "<h1> Devops Successfull!</h1><p>Python + Docker + Git + AWS running"

if __name__ == "__main__":
    app.run(host='0.0.0.0',port=5000)
