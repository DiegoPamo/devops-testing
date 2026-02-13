# Test 3 – Postgres Query & Index Optimization

## What I did and why

The goal was to return all addresses for a given user, ordered by most recent first. The original query worked, but it was doing a lot of unnecessary work to get there.

---

## The original query

```sql
SELECT a.*
FROM users u
RIGHT JOIN addresses a
  ON a.user_id = u.id
WHERE u.id = 42
ORDER BY a.created_at DESC;
```

The first thing I noticed is that the query joins the `users` table but doesn't actually use any data from it — the only thing it does is filter by `u.id = 42`, which is the same as `a.user_id = 42`. The `RIGHT JOIN` is also misleading here: it implies we want addresses even without a matching user, but then the `WHERE u.id = 42` cancels that out anyway.

On top of that, there were no indexes on the table, so Postgres had to scan all 1,000,000 rows in `addresses` just to find the 100 that belong to user 42.

---

## What I changed

### Query

I simplified it to just what it needs to do:

```sql
SELECT *
FROM addresses
WHERE user_id = 42
ORDER BY created_at DESC;
```

No join needed. We're only looking for addresses, so we go straight to the `addresses` table and filter by `user_id`.

### Schema

```sql
-- Primary keys for users and addresses tables
ALTER TABLE users ADD PRIMARY KEY (id);
ALTER TABLE addresses ADD PRIMARY KEY (id);

-- Add foreign key for table addresses
ALTER TABLE addresses
ADD CONSTRAINT fk_addresses_user_id
FOREIGN KEY (user_id) REFERENCES users(id);

-- Composite index: user_id for filtering, created_at DESC to avoid sorting
CREATE INDEX idx_addresses_user_created
ON addresses(user_id, created_at DESC);
```

The composite index on `(user_id, created_at DESC)` is the key change. With it, Postgres can go directly to the rows for a given user, and they're already sorted by date — so there's no need for a separate sort step.

---

## Before vs after

|                | Before                          | After             |
| -------------- | ------------------------------- | ----------------- |
| Query plan     | Parallel Seq Scan + Nested Loop | Bitmap Index Scan |
| Rows scanned   | ~1,000,000                      | 100               |
| Execution time | 21.549 ms                       | 0.191 ms          |

### Before

```
Parallel Seq Scan on addresses
  Filter: (user_id = 42)
  Rows Removed by Filter: 333,300
Execution Time: 21.549 ms
```

### After

```
Bitmap Index Scan on idx_addresses_user_created
  Index Cond: (user_id = 42)
Execution Time: 0.191 ms
```

The query went from scanning the entire table to reading only the rows it needed. About 99% faster, and it'll scale much better as the dataset grows.

---

## Data generation

To test this I populated the database with:

- 10,000 users
- 1,000,000 addresses (100 per user)
- Random timestamps spread across the last 5 years
