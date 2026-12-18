-- Week 10, Part 1: SQL on its own. Run the blocks in order (DB Browser for SQLite or sqliteonline.com).

-- 2. CREATE TABLE
CREATE TABLE games (
    id     INTEGER PRIMARY KEY AUTOINCREMENT,
    title  TEXT NOT NULL,
    genre  TEXT NOT NULL,
    year   INTEGER,
    rating REAL
);

-- 3. INSERT
INSERT INTO games (title, genre, year, rating)
VALUES ('Hollow Knight', 'Platformer', 2017, 9.1);

INSERT INTO games (title, genre, year, rating) VALUES
    ('Celeste',        'Platformer', 2018, 8.9),
    ('Stardew Valley', 'Simulation', 2016, 8.7),
    ('Portal 2',       'Puzzle',     2011, 9.5),
    ('Tetris',         'Puzzle',     1984, 9.0),
    ('Hades',          'Roguelike',  2020, 9.3),
    ('Minecraft',      'Sandbox',    2011, 8.8);

-- 4. SELECT
SELECT * FROM games;
SELECT title, rating FROM games;

-- 5. WHERE
SELECT title, year FROM games WHERE genre = 'Puzzle';
SELECT title, year, rating FROM games WHERE year > 2015 AND rating >= 9.0;
SELECT title FROM games WHERE title LIKE '%craft%';

-- 6. ORDER BY and LIMIT
SELECT title, rating FROM games ORDER BY rating DESC;
SELECT title, rating FROM games ORDER BY rating DESC LIMIT 3;

-- 7. Count and summarise
SELECT COUNT(*) FROM games;
SELECT AVG(rating), MAX(rating), MIN(year) FROM games;
SELECT genre, COUNT(*) AS how_many, AVG(rating) AS average_rating
FROM games
GROUP BY genre
ORDER BY how_many DESC;

-- 8. UPDATE and DELETE
UPDATE games SET rating = 9.2 WHERE title = 'Tetris';
SELECT title, rating FROM games WHERE title = 'Tetris';
DELETE FROM games WHERE year < 1990;
SELECT COUNT(*) FROM games;
