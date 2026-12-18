-- Week 10, Part 1: Exercises (run after 01_sql_basics.sql)

-- 1. Every game whose genre is Puzzle
SELECT * FROM games WHERE genre = 'Puzzle';

-- 2. Titles and ratings of games released after 2015, best rating first
SELECT title, rating FROM games WHERE year > 2015 ORDER BY rating DESC;

-- 3. How many games in each genre
SELECT genre, COUNT(*) FROM games GROUP BY genre;

-- 4. Average rating of the Platformer games
SELECT AVG(rating) FROM games WHERE genre = 'Platformer';

-- 5. Change the rating of Minecraft to 9.0
UPDATE games SET rating = 9.0 WHERE title = 'Minecraft';

-- 6. Delete every game with a rating below 8.8 (check with SELECT first)
SELECT * FROM games WHERE rating < 8.8;
DELETE FROM games WHERE rating < 8.8;
