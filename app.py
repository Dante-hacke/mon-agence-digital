from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    # Ici, Flask va chercher le fichier index.html dans le dossier templates
    return render_template('index.html')
@app.route('/contact', methods=['POST'])
def contact():
    nom = request.form.get('nom')
    message = request.form.get('message')
    # Pour l'instant on l'affiche juste dans la console VS Code
    print(f"NOUVEAU CLIENT ! Nom: {nom}, Projet: {message}")
    return f"<h1>Merci {nom} !</h1><p>J'ai bien reçu votre projet. Je vous recontacte vite.</p>"


if __name__ == '__main__':
    import os
port = int(os.environ.get("PORT", 8000))
app.run(debug=True, host="0.0.0.0", port=port)
