import time
import math
from flask import Flask, jsonify, make_response, request
from flask_cors import CORS 
from functools import lru_cache
import numpy as np


app = Flask(__name__)
CORS(app) 

# ======== FIRST SOLUTION ========
# def calculate_pi() -> float:
#     return math.pi

# ======== SECOND SOLUTION =======
# @lru_cache(maxsize=1) 
# def calculate_pi(iterations: int = 1_000_000) -> float:
#     pi = 0.0
#     sign = 1.0
#     for i in range(iterations):
#         pi += sign / (2 * i + 1)
#         sign *= -1.0
#     return 4.0 * pi

# ======== THIRD SOLUTION  =======
# def calculate_pi(iterations: int = 1_000_000) -> float:
#     i = np.arange(iterations)
#     signs = np.where(i % 2 == 0, 1.0, -1.0)
#     return 4.0 * np.sum(signs / (2 * i + 1))

def calculate_pi(iterations: int = 1_000_000) -> float:
    pi = 0.0
    sign = 1.0
    for i in range(iterations):
        pi += sign / (2 * i + 1)
        sign *= -1.0
    return 4.0 * pi


@app.get("/")
def root():
    user_agent = request.headers.get("User-Agent", "").lower()
    if "curl" in user_agent:
        return make_response(
            jsonify(error="curl is not allowed for this endpoint"),
            403,
        )

    start = time.perf_counter()
    pi_value = calculate_pi()
    duration = time.perf_counter() - start

    response = make_response(
        jsonify(
            message="Welcome to the backend service",
            pi=pi_value,
            calculation_time_seconds=duration,
        )
    )

    response.headers["X-HEADER-ADD"] = "Heres is how we could add EXTRA headers"

    return response


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
