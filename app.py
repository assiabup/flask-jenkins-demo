from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Bonjour ! Bienvenue sur mon application Flask."

@app.route('/about')
def about():
    return "Ceci est une application de test pour Jenkins CI/CD."
    
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
