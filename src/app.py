from flask import Flask
from db import get_connection

app = Flask(__name__)

@app.route("/")
def hola():
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT 'Conexión exitosa a MySQL!'")
        result = cursor.fetchone()[0]
        return f"<h1>Hola Mundo!</h1><p>{result}</p>"
    except Exception as e:
        return f"Error conectando a MySQL: {str(e)}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
