from flask import Flask, jsonify, render_template, request
import requests

app = Flask(
    __name__,
    template_folder="templates",
    static_folder="static"
)

RANDOMUSER_URL = "https://randomuser.me/api/"

def fetch_people(results=10):
    params = {
        "results": results,
        "inc": "name,gender,location,email,dob,picture",
        "noinfo": True
    }

    response = requests.get(RANDOMUSER_URL, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()

    people = []

    for u in data["results"]:
        people.append({
            "nombre": f"{u['name']['first']} {u['name']['last']}",
            "genero": u["gender"],
            "ubicacion": f"{u['location']['city']}, {u['location']['country']}",
            "correo": u["email"],
            "fecha_nacimiento": u["dob"]["date"][:10],
            "fotografia": u["picture"]["large"]
        })

    return people

#RUTA DEL LA VISTA HTML
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/people", methods=["GET"])
def get_people():
    results = request.args.get("results", 10, type=int)

    try:
        people = fetch_people(results)
        return jsonify({
            "count": len(people),
            "data": people
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/health")
def health():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(debug=True)
