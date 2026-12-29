
from flask import Flask, request, jsonify
from flask_cors import CORS

from database import create_table, get_connection
from models import predict_movie_genre

app = Flask(__name__)
CORS(app)

# Create database table
create_table()


# Home route
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Movie Genre Classification API is running!"
    })


# CREATE + PREDICT
@app.route("/api/predict", methods=["POST"])
def predict():

    data = request.get_json()

    if not data:
        return jsonify({"error": "JSON body is required"}), 400

    title = data.get("title", "").strip()
    description = data.get("description", "").strip()

    if not title or not description:
        return jsonify({
            "error": "Title and description are required"
        }), 400

    # Call ML model
    genre, confidence = predict_movie_genre(description)

    # Save prediction in database
    connection = get_connection()

    cursor = connection.execute("""
        INSERT INTO movies
        (title, description, predicted_genre, confidence)
        VALUES (?, ?, ?, ?)
    """, (title, description, genre, confidence))

    movie_id = cursor.lastrowid

    connection.commit()
    connection.close()

    return jsonify({
        "message": "Prediction successful!",
        "id": movie_id,
        "title": title,
        "predicted_genre": genre,
        "confidence": confidence
    }), 201


# READ ALL MOVIES
@app.route("/api/movies", methods=["GET"])
def get_movies():

    connection = get_connection()

    movies = connection.execute(
        "SELECT * FROM movies ORDER BY id DESC"
    ).fetchall()

    connection.close()

    return jsonify([dict(movie) for movie in movies])


# READ ONE MOVIE
@app.route("/api/movies/<int:movie_id>", methods=["GET"])
def get_movie(movie_id):

    connection = get_connection()

    movie = connection.execute(
        "SELECT * FROM movies WHERE id = ?",
        (movie_id,)
    ).fetchone()

    connection.close()

    if movie is None:
        return jsonify({"error": "Movie not found"}), 404

    return jsonify(dict(movie))


# UPDATE MOVIE
@app.route("/api/movies/<int:movie_id>", methods=["PUT"])
def update_movie(movie_id):

    data = request.get_json()

    if not data:
        return jsonify({"error": "JSON body is required"}), 400

    title = data.get("title", "").strip()
    description = data.get("description", "").strip()

    if not title or not description:
        return jsonify({
            "error": "Title and description are required"
        }), 400

    # Re-predict genre after description update
    genre, confidence = predict_movie_genre(description)

    connection = get_connection()

    cursor = connection.execute("""
        UPDATE movies
        SET title = ?,
            description = ?,
            predicted_genre = ?,
            confidence = ?
        WHERE id = ?
    """, (title, description, genre, confidence, movie_id))

    connection.commit()
    connection.close()

    if cursor.rowcount == 0:
        return jsonify({"error": "Movie not found"}), 404

    return jsonify({
        "message": "Movie updated successfully!",
        "predicted_genre": genre,
        "confidence": confidence
    })


# DELETE MOVIE
@app.route("/api/movies/<int:movie_id>", methods=["DELETE"])
def delete_movie(movie_id):

    connection = get_connection()

    cursor = connection.execute(
        "DELETE FROM movies WHERE id = ?",
        (movie_id,)
    )

    connection.commit()
    connection.close()

    if cursor.rowcount == 0:
        return jsonify({"error": "Movie not found"}), 404

    return jsonify({
        "message": "Movie deleted successfully!"
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)
