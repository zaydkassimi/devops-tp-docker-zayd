import os

from flask import Flask

app = Flask(__name__)


def check_database():
    """Teste la connexion a la base de donnees PostgreSQL."""
    try:
        import psycopg2

        connection = psycopg2.connect(
            host=os.environ.get("DB_HOST", "zayd-db"),
            database=os.environ.get("DB_NAME", "zayddb"),
            user=os.environ.get("DB_USER", "zayd"),
            password=os.environ.get("DB_PASSWORD", "zayd"),
        )
        cursor = connection.cursor()
        cursor.execute("SELECT version();")
        version = cursor.fetchone()[0]
        cursor.close()
        connection.close()
        return True, version
    except Exception as error:
        return False, str(error)


@app.route("/")
def home():
    connected, detail = check_database()
    if connected:
        status = "Base de donnees connectee"
    else:
        status = "Base de donnees non connectee : " + detail
    return (
        "<h1>Bienvenue sur l'application de Zayd</h1>"
        "<p>Application Python (Flask) avec Docker et PostgreSQL.</p>"
        "<p>" + status + "</p>"
    )


@app.route("/health")
def health():
    connected, _ = check_database()
    if connected:
        return "OK - base de donnees connectee", 200
    return "Erreur - base de donnees non connectee", 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
