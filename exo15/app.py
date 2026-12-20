# Import des fonctions Flask (Cours slide 97)
from flask import Flask, render_template, request, redirect

# Import du connecteur Flask-MySQL (Cours slide 98)
from flaskext.mysql import MySQL

# Création du serveur Flask (Cours slide 97)
app = Flask(__name__)

# Création du connecteur MySQL (Cours slide 99)
mysql = MySQL()

# Paramètres obligatoires du serveur MySQL (Cours slides 101-102)
app.config['MYSQL_DATABASE_HOST'] = 'localhost'
app.config['MYSQL_DATABASE_PORT'] = 3306
app.config['MYSQL_DATABASE_USER'] = 'root'
app.config['MYSQL_DATABASE_PASSWORD'] = 'pass_root'
app.config['MYSQL_DATABASE_DB'] = 'db_persons'

# Initialisation du connecteur avec Flask (Cours slide 100)
mysql.init_app(app)


# Route affichant les données enregistrées dans la base (Cours slide 103)
@app.route('/')
def index():
    conn = mysql.connect()
    cursor = conn.cursor()

    # Requête SELECT : lecture de toutes les personnes (Cours slide 103)
    cursor.execute("SELECT * FROM person")
    data = cursor.fetchall()

    cursor.close()
    conn.close()

    # Envoi des données au template Jinja2 (Cours slide 104)
    return render_template('index.html', data=data)


# Insertion d'une personne (Cours slide 108)
@app.route('/formAdd')
def formAdd():
    # render_template génère la page HTML à partir du template Jinja2.
    return render_template('formAdd.html')


# Route /addPerson : réception puis insertion des données du formulaire
# Cours Slide 108 : lecture des valeurs POST, connexion, INSERT et commit.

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
    return redirect('/formAdd')



# Affichage du formulaire de mise à jour (TP7 slide 36)
@app.route('/formUpdate')
def formUpdate():
    return render_template('formUpdate.html')


# Mise à jour d'une personne (Cours slide 108)
@app.route('/updatePerson', methods=['POST'])
def doUpdatePerson():
    id = request.form['valId']
    nom = request.form['valNom']
    prenom = request.form['valPrenom']
    points = request.form['valPoints']

    conn = mysql.connect()
    cursor = conn.cursor()

    # Requête UPDATE avec WHERE pour cibler l'identifiant (TP7 slide 37)
    cursor.execute(
        "UPDATE person SET nom=%s, prenom=%s, points=%s WHERE id=%s",
        (nom, prenom, points, id)
    )

    conn.commit()
    cursor.close()
    conn.close()

    return redirect('/')


# Affichage du formulaire de suppression (TP7 slide 40)
@app.route('/formDelete')
def formDelete():
    return render_template('formDelete.html')


# Suppression d'une personne (Cours slide 108)
@app.route('/deletePerson', methods=['POST'])
def deletePerson():
    id = request.form['valId']

    conn = mysql.connect()
    cursor = conn.cursor()

    # Requête DELETE avec WHERE (TP7 slide 41)
    cursor.execute("DELETE FROM person WHERE id=%s", (id,))

    conn.commit()
    cursor.close()
    conn.close()

    return redirect('/')


# Lancement du serveur Flask (Cours slide 97)
if __name__ == '__main__':
    app.run(port=5000, debug=True)