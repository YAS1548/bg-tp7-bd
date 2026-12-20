# ==========================================================================
# Exercice 14 - Ajout, modification et suppression avec MySQL
# Cours slides 97-108 : Flask, MySQL, formulaires POST et requêtes SQL
# TP7 slides 32-40 : insertion, mise à jour et suppression
# ==========================================================================

# Import Flask (Cours slide 97)
from flask import Flask, render_template, request, redirect
# Import Flask-MySQL (Cours slide 98)
from flaskext.mysql import MySQL

app = Flask(__name__)  # Serveur Web Flask (Cours slide 97)
mysql = MySQL()        # Connecteur MySQL (Cours slide 99)

# Connexion obligatoires (Cours slides 101-102)
app.config['MYSQL_DATABASE_HOST'] = 'localhost'
app.config['MYSQL_DATABASE_PORT'] = 3306
app.config['MYSQL_DATABASE_USER'] = 'root'
app.config['MYSQL_DATABASE_PASSWORD'] = 'pass_root'
app.config['MYSQL_DATABASE_DB'] = 'db_persons'
mysql.init_app(app)  # Liaison Flask/MySQL (Cours slide 100)


@app.route('/formAdd')
def formAdd():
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



@app.route('/formUpdate')
def formUpdate():
    return render_template('formUpdate.html')


@app.route('/updatePerson', methods=['POST'])
def doUpdatePerson():
    id = request.form['valId']
    nom = request.form['valNom']
    prenom = request.form['valPrenom']
    points = request.form['valPoints']

    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE person SET nom=%s, prenom=%s, points=%s WHERE id=%s",
        (nom, prenom, points, id)
    )
    conn.commit()
    cursor.close()
    conn.close()
    return redirect('/formUpdate')


@app.route('/formDelete')
def formDelete():
    return render_template('formDelete.html')


@app.route('/deletePerson', methods=['POST'])
def deletePerson():
    id = request.form['valId']

    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM person WHERE id=%s", (id,))
    conn.commit()
    cursor.close()
    conn.close()
    return redirect('/formDelete')


# Lancement du serveur Flask (Cours slide 97)
if __name__ == '__main__':
    app.run(port=5000, debug=True)