# Week 9 – Task 4: Reflection answers

1. **Why does `generate_hash()` return a different string each time for the same password?**
   Because `bcrypt.gensalt()` makes a new random salt every time. The salt is mixed into the hash and stored at the start of it, so the same password gives a different hash each time.

2. **If two users had the same password, would their stored hashes be identical?**
   No. Each user gets their own random salt, so the two hashes are different. An attacker who sees the database cannot tell that the two users share a password, and cannot use one pre-computed table (rainbow table) to crack them all.

3. **Why use `bcrypt.checkpw()` instead of comparing hash strings with `==`?**
   Hashing the typed password again gives a new salt, so it would never equal the stored hash. `checkpw()` reads the salt (and cost) out of the stored hash and hashes the typed password with that same salt before comparing. It also compares in constant time, which avoids timing attacks.
