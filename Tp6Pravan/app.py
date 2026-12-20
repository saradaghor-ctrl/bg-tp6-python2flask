from flask import Flask, render_template, request, redirect, url_for
import json

app = Flask(__name__)
#list de personnes vu en slide 32
persons = [
    {"nom": "nom1", "prenom": "prenom1", "points": 5},
    {"nom": "nom2", "prenom": "prenom2", "points": 10},
    {"nom": "nom3", "prenom": "prenom3", "points": 15},
]

#fonction statistiques vu en slide 41
def statistiques():
    lignes = len(persons)
    points = sum(p["points"] for p in persons)
    return lignes, points

#app route index vu en slide 105 
@app.route("/")
def index():
    lignes, points = statistiques()
    #envoi des données à la vue index.html vu en slide 126
    return render_template("index.html", persons=persons, lignes=lignes, points=points)

#app route formAdd vu en slide 105
@app.route("/formAdd")
def form_add():
    return render_template("formAdd.html")
    #envoi des données à la vue formAdd.html vu en slide 126


#app route addPerson avec méthode POST vu en slide 132
@app.route("/addPerson", methods=["POST"])
def add_person():
    #récupération des données du formulaire vu en slide 132
    nom = request.form.get("nom", "").strip()

    prenom = request.form.get("prenom", "").strip()
    points = request.form.get("points", "").strip()

    if nom and prenom and points != "":
        try:
            persons.append({"nom": nom, "prenom": prenom, "points": int(points)})
        except ValueError:
            pass

    return redirect(url_for("index"))
    #redirection vers la page index



@app.route("/formDelete")
def form_delete():
    return render_template("formDelete.html")
    #envoi des données à la vue formDelete.html vu en slide 126

#app route deletePerson avec méthode POST vu en slide 132
@app.route("/deletePerson", methods=["POST"])
def delete_person():
    #récupération des données du formulaire vu en slide 132
    id_str = request.form.get("id", "").strip()
    #condition si l'id est un chiffre et si sa position est valide dans la liste de personnes vu en slide 35

    if id_str.isdigit():
        position = int(id_str)
        if 1 <= position <= len(persons):
            persons.pop(position - 1)

    return redirect(url_for("index"))

#app route dataJson vu en slide 105
@app.route("/dataJson")
def data_json():
    lignes, points = statistiques()
    data = {"persons": persons, "lignes": lignes, "points": points}
    #encoder les données en JSON vu en slide 33
    data_json_str = json.dumps(data, ensure_ascii=False)
    return render_template("dataJson.html", data_json=data_json_str)
    #envoi des données à la vue dataJson.html vu en slide 126


if __name__ == "__main__":
    app.run(debug=True)
#lancement de l'application en mode debug vu en slide 99