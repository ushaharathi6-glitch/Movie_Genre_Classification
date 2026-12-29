
const API_URL = "http://127.0.0.1:5000/api";

// Movie poster catalogue
const POSTERS = {
    "inception":
        "https://image.tmdb.org/t/p/w500/9gk7adHYeDvHkCSEqAvQNLV5Uge.jpg",

    "interstellar":
        "https://image.tmdb.org/t/p/w500/kCGlIMHnOm8JPXq3rXM6c5wMxcT.jpg",

    "titanic":
        "https://image.tmdb.org/t/p/w500/9xjZS2rlVxm8SFx8kPC3aIGCOYQ.jpg",

    "joker":
        "https://image.tmdb.org/t/p/w500/udDclJoHjfjb8Ekgsd4FDteOkCU.jpg",

    "avatar":
        "https://image.tmdb.org/t/p/w500/kyeqWdyUXW608qlYkRqosgbbJyK.jpg",

    "the dark knight":
        "https://image.tmdb.org/t/p/w500/qJ2tW6WMUDux911r6m7haRef0WH.jpg",

    "drishyam":
        "https://image.tmdb.org/t/p/w500/5nO5CN9J6qV5jR5cQ9Q5Y5J5.jpg",

    "dangal":
        "https://image.tmdb.org/t/p/w500/7G8Wz4zK7gW8g7g8Wz4zK7gW8g7.jpg",

    "the conjuring":
        "https://image.tmdb.org/t/p/w500/wVYREutTvI2tmxr6ujrHT704wGF.jpg",

    "3 idiots":
        "https://image.tmdb.org/t/p/w500/66A9MqXOyVFCssoloscw79z8Tew.jpg"
};

// HTML elements
const movieForm = document.getElementById("movieForm");
const titleInput = document.getElementById("title");
const descriptionInput = document.getElementById("description");

const result = document.getElementById("result");
const genreResult = document.getElementById("genreResult");
const confidenceResult = document.getElementById("confidenceResult");

const message = document.getElementById("message");
const movieList = document.getElementById("movieList");

const totalMovies = document.getElementById("totalMovies");
const totalGenres = document.getElementById("totalGenres");

const predictBtn = document.getElementById("predictBtn");
const searchInput = document.getElementById("searchInput");

let allMovies = [];

// Find poster using movie title
function getPoster(title) {

    const normalizedTitle = title
        .toLowerCase()
        .trim()
        .replace(/[^\w\s]/g, "")
        .replace(/\s+/g, " ");

    return POSTERS[normalizedTitle] || null;
}

// CREATE: Predict and save movie
movieForm.addEventListener("submit", async (event) => {

    event.preventDefault();

    const title = titleInput.value.trim();
    const description = descriptionInput.value.trim();

    if (!title || !description) {
        message.textContent = "Please enter all details.";
        return;
    }

    predictBtn.disabled = true;
    predictBtn.textContent = "Predicting...";
    message.textContent = "";

    try {

        const response = await fetch(`${API_URL}/predict`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                title,
                description
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Prediction failed");
        }

        genreResult.textContent = data.predicted_genre;

        confidenceResult.textContent =
            `Confidence: ${data.confidence}%`;

        result.classList.remove("hidden");

        message.textContent = data.message;

        movieForm.reset();

        await loadMovies();

    } catch (error) {

        message.textContent = error.message;

    } finally {

        predictBtn.disabled = false;
        predictBtn.textContent = "✦ Predict Movie Genre";

    }

});

// READ: Load all saved movies
async function loadMovies() {

    try {

        const response = await fetch(`${API_URL}/movies`);

        if (!response.ok) {
            throw new Error("Unable to load movies");
        }

        allMovies = await response.json();

        displayMovies(allMovies);
        updateStatistics(allMovies);

    } catch (error) {

        movieList.textContent = error.message;

    }

}

// Display saved movies with posters
function displayMovies(movies) {

    movieList.replaceChildren();

    if (movies.length === 0) {

        const empty = document.createElement("p");
        empty.className = "empty";
        empty.textContent = "No movies found.";

        movieList.appendChild(empty);
        return;
    }

    movies.forEach(movie => {

        const card = document.createElement("div");
        card.className = "movie-card";

        // Poster
        const poster = document.createElement("img");
        poster.className = "movie-poster";
        poster.alt = `${movie.title} movie poster`;
        poster.loading = "lazy";

        const posterUrl = getPoster(movie.title);

        if (posterUrl) {

            poster.src = posterUrl;

            poster.onerror = () => {
                poster.replaceWith(createPosterFallback(movie.title));
            };

        } else {

            poster.replaceWith(createPosterFallback(movie.title));

        }

        // Movie information container
        const info = document.createElement("div");
        info.className = "movie-info";

        const heading = document.createElement("h3");
        heading.textContent = movie.title;

        const description = document.createElement("p");
        description.textContent = movie.description;

        const genre = document.createElement("span");
        genre.className = "genre";
        genre.textContent = movie.predicted_genre;

        const confidence = document.createElement("p");
        confidence.textContent =
            `Confidence: ${movie.confidence}%`;

        // Action buttons
        const actions = document.createElement("div");
        actions.className = "actions";

        const editButton = document.createElement("button");
        editButton.textContent = "Edit";
        editButton.className = "edit-btn";

        editButton.addEventListener("click", () => {
            editMovie(movie.id);
        });

        const deleteButton = document.createElement("button");
        deleteButton.textContent = "Delete";
        deleteButton.className = "delete-btn";

        deleteButton.addEventListener("click", () => {
            deleteMovie(movie.id);
        });

        actions.append(editButton, deleteButton);

        info.append(
            heading,
            description,
            genre,
            confidence,
            actions
        );

        card.append(poster || createPosterFallback(movie.title), info);

        movieList.appendChild(card);

    });

}

// Fallback when a poster is not available
function createPosterFallback(title) {

    const fallback = document.createElement("div");

    fallback.className = "movie-poster poster-fallback";

    const icon = document.createElement("span");
    icon.textContent = "🎬";

    const text = document.createElement("p");
    text.textContent = title;

    fallback.append(icon, text);

    return fallback;

}

// UPDATE: Dashboard statistics
function updateStatistics(movies) {

    totalMovies.textContent = movies.length;

    const genres = new Set(
        movies.map(movie => movie.predicted_genre)
    );

    totalGenres.textContent = genres.size;

}

// UPDATE: Edit movie
async function editMovie(id) {

    const movie = allMovies.find(
        item => String(item.id) === String(id)
    );

    if (!movie) return;

    const newTitle = prompt(
        "Enter new movie title:",
        movie.title
    );

    if (newTitle === null) return;

    const newDescription = prompt(
        "Enter new movie description:",
        movie.description
    );

    if (newDescription === null) return;

    if (!newTitle.trim() || !newDescription.trim()) {
        alert("Title and description cannot be empty.");
        return;
    }

    try {

        const response = await fetch(
            `${API_URL}/movies/${id}`,
            {
                method: "PUT",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    title: newTitle.trim(),
                    description: newDescription.trim()
                })
            }
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Update failed");
        }

        alert("Movie updated successfully!");

        await loadMovies();

    } catch (error) {

        alert(error.message);

    }

}

// DELETE: Delete movie
async function deleteMovie(id) {

    const confirmed = confirm(
        "Are you sure you want to delete this movie?"
    );

    if (!confirmed) return;

    try {

        const response = await fetch(
            `${API_URL}/movies/${id}`,
            {
                method: "DELETE"
            }
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Delete failed");
        }

        alert(data.message);

        await loadMovies();

    } catch (error) {

        alert(error.message);

    }

}

// SEARCH: Filter movies
searchInput.addEventListener("input", () => {

    const searchTerm = searchInput.value.toLowerCase().trim();

    const filteredMovies = allMovies.filter(movie => {

        return (
            movie.title.toLowerCase().includes(searchTerm) ||
            movie.predicted_genre.toLowerCase().includes(searchTerm)
        );

    });

    displayMovies(filteredMovies);

});

// Load movies when website opens
loadMovies();