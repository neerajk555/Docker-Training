from flask import Flask
import os
import redis

app = Flask(__name__)

# Redis connection (service name 'redis' becomes hostname via Compose DNS)
redis_host = os.getenv("REDIS_HOST", "redis")
redis_port = int(os.getenv("REDIS_PORT", "6379"))
r = redis.Redis(host=redis_host, port=redis_port, decode_responses=True)

@app.route("/")
def index():
    count = r.incr("hits")
    return f"Hello from Docker Compose! Page viewed {count} times.\n"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
