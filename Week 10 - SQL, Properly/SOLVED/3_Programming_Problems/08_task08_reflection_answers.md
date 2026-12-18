# Week 10 – Task 8: Reflection answers

1. **What is the difference between `fetchall()` and `fetchone()`?**
   `fetchall()` returns every remaining row of the result as a list of tuples (an empty list if there are none). `fetchone()` returns only the next row as one tuple, or `None` when there are no more rows. Use `fetchone()` when you expect one row, such as looking up one username.

2. **What would happen if you called `DELETE FROM users` without a `WHERE` clause?**
   Every row in the `users` table would be deleted. The table itself stays, but it is empty. That is why you write the same `WHERE` in a `SELECT` first and check which rows it finds.

3. **Why does `data.to_sql('cyber_incidents', conn, if_exists='replace')` need `if_exists`?**
   By default (`if_exists='fail'`) pandas raises an error if the table already exists, so running the code a second time would crash. `'replace'` drops the old table and writes a new one. `'append'` would add the rows again underneath, which would duplicate them.
