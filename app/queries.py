from sqlalchemy import text

SEARCH_MOVIES = text("""
    SELECT movie_id, title, genres, average_rating, rating_count
    FROM movies
    WHERE title ILIKE :pattern
    ORDER BY rating_count DESC, average_rating DESC
    LIMIT :limit
""")

GET_MOVIE = text("""
    SELECT movie_id, title, genres, average_rating, rating_count
    FROM movies
    WHERE movie_id = :movie_id
""")

GET_SIMILAR_MOVIES = text("""
    SELECT
        m.movie_id,
        m.title,
        m.genres,
        m.average_rating,
        m.rating_count,
        s.similarity,
        s.common_raters,
        s.rank
    FROM movie_similarities AS s
    JOIN movies AS m ON m.movie_id = s.similar_movie_id
    WHERE s.movie_id = :movie_id
    ORDER BY s.rank
    LIMIT :limit
""")

GET_USER_BY_USERNAME = text("""
    SELECT id, username, email, password_hash FROM users WHERE username = :username
""")

CREATE_USER = text("""
    INSERT INTO users (username, email, password_hash)
    VALUES (:username, :email, :password_hash)
    RETURNING id
""")

# Tìm user bằng email
GET_USER_BY_EMAIL = text("""
    SELECT id, username, email FROM users WHERE email = :email
""")

# Cập nhật mật khẩu mới
UPDATE_PASSWORD = text("""
    UPDATE users SET password_hash = :password_hash WHERE email = :email
""")