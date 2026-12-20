
# Exercice 13 - Ajout et mise à jour des personnes avec MySQL
# Cours slides 97-108 : Flask, Flask-MySQL, routes, formulaires et requêtes
# TP7 slides 32-36 : exercice 12 (ajout) et exercice 13 (mise à jour)

# Import Flask (Cours slide 97)
from flask import Flask, render_template, request, redirect
# Import du connecteur Flask-MySQL (Cours slide 98)
from flaskext.mysql import MySQL

# Création du serveur Flask (Cours slide 97)
app = Flask(__name__)
# Création du connecteur MySQL (Cours slide 99)
mysql = MySQL()

# Configuration obligatoire (Cours slides 101-102)
app.config['MYSQL_DATABASE_HOST'] = 'localhost'
app.config['MYSQL_DATABASE_PORT'] = 3306
app.config['MYSQL_DATABASE_USER'] = 'root'
app.config['MYSQL_DATABASE_PASSWORD'] = 'pass_root'
app.config['MYSQL_DATABASE_DB'] = 'db_persons'

# Initialisation du connecteur (Cours slide 100)
mysql.init_app(app)


@app.route('/formAdd')
def formAdd():
    # Affichage du formulaire d'ajout (TP7 slide 32)
    return render_template('formAdd.html')


@app.route('/addPerson', methods=['POST'])
def doAddPerson():
    # Récupération des champs HTML envoyés avec la méthode POST.
    # Les names doivent correspondre exactement aux formulaires HTML.
    nom = request.form['valNom']
    prenom = request.form['valPrenom']
    points = request.form['valPoints']

    # Ouverture d'une connexion vers la base db_persons.
    conn = mysql.connect()

    # Création du curseur permettant d'exécuter les requêtes SQL.
    cursor = conn.cursor()


    cursor.execute("SELECT max(id) from PERSON")       # calcul du nouvel id
    max_ID = cursor.fetchall()[0][0]
    new_ID = str(max_ID + 1)
   

    cursor.execute(
      "INSERT INTO person VALUES("+new_ID+', "'+nom+'", "'+prenom+'",'+points+')'
    )

    # Validation de la modification dans la base de données.
    conn.commit()

    # Fermeture du curseur puis de la connexion pour libérer les ressources.
    cursor.close()
    conn.close()

    # Redirection vers le formulaire d'ajout après insertion.
    # Cours Slide 109 : réponse HTTP envoyée après l'action.
    return redirect('/formAdd')# Retour au formulaire (Cours slide 109)


@app.route('/formUpdate')
def formUpdate():
    # Affichage du formulaire de mise à jour (TP7 slide 36)
    return render_template('formUpdate.html')


@app.route('/updatePerson', methods=['POST'])
def doUpdatePerson():
    id = request.form['valId']
    nom = request.form['valNom']
    prenom = request.form['valPrenom']
    points = request.form['valPoints']

    conn = mysql.connect()
    cursor = conn.cursor()

    # UPDATE avec WHERE : modification de la bonne personne
    cursor.execute(
        "UPDATE person SET nom=%s, prenom=%s, points=%s WHERE id=%s",
        (nom, prenom, points, id)
    )
    conn.commit()                # Validation de la mise à jour (Cours slide 108)
    cursor.close()
    conn.close()

    return redirect('/formUpdate')


# Lancement du serveur Flask sur le port 5000 (Cours slide 97)
if __name__ == '__main__':
    app.run(port=5000, debug=True)