from flask import Flask, abort, redirect, render_template, request

app = Flask(__name__)

games = [
    {"id": 1, "title": "Каркассон"},
    {"id": 2, "title": "Мафия"},
    {"id": 3, "title": "Монополия"},
]


def get_game(game_id):
    game = next((game for game in games if game["id"] == game_id), None)
    if game is None:
        abort(404)
    return game


@app.route("/")
def index():
    query = request.args.get("q", "").lower()
    result = [game for game in games if query in game["title"].lower()]
    return render_template("index.html", games=result, query=query)


@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        game_id = max((game["id"] for game in games), default=0) + 1
        games.append({"id": game_id, "title": request.form["title"]})
        return redirect("/")
    return render_template("add.html")


@app.route("/edit/<int:game_id>", methods=["GET", "POST"])
def edit(game_id):
    game = get_game(game_id)
    if request.method == "POST":
        game["title"] = request.form["title"]
        return redirect("/")
    return render_template("edit.html", game=game)


@app.post("/delete/<int:game_id>")
def delete(game_id):
    games.remove(get_game(game_id))
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
