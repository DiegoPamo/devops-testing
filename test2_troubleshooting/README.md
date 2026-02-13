# DevOps Test 2 – Troubleshooting & Performance

## Part 1 – Fix: CORS Error

### Problem

The frontend was calling the backend via `fetch()` from JavaScript. Since they run on different ports, the browser blocked the request — different ports count as different origins.

It worked fine from the browser URL bar or Postman, but not from the frontend.

Browser console:

```
TypeError: Failed to fetch
```

### Fix

Added `flask-cors` to the backend.

**`requirements.txt`**

```
flask-cors
```

**`app.py`**

```python
from flask_cors import CORS
CORS(app)
```

---

## Part 2 – PI Calculation

### Problem

Looking at `app.py`, the calculation was running 1,000,000 iterations in a pure Python loop — slow algorithm and slow execution.

Baseline: ~0.5–2s per request.

### Approaches I tried (commented in `app.py`)

**Option 1 – `math.pi`**

```python
return math.pi
```

PI is already in Python's standard library. No calculation needed at all.

**Option 2 – `lru_cache`**

```python
@lru_cache(maxsize=1)
def calculate_pi(iterations: int = 1_000_000) -> float:
```

PI doesn't change between requests, so calculate once and cache it.

**Option 3 – NumPy**

```python
i = np.arange(iterations)
signs = np.where(i % 2 == 0, 1.0, -1.0)
return 4.0 * np.sum(signs / (2 * i + 1))
```

Replaces the Python loop with NumPy array ops. Faster on every request, not just after the first.
