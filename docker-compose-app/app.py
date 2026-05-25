from flask import Flask, request, jsonify
import redis
import os

app = Flask(__name__)

# Connect to Redis container (service name = "redis" from docker-compose)
r = redis.Redis(host='redis', port=6379, decode_responses=True)

@app.route('/')
def home():
    count = r.incr('visit_count')
    return f"""
    <h1>🐳 Docker Compose App</h1>
    <p>This page has been visited <strong>{count}</strong> time(s).</p>
    <p>Flask + Redis running as multi-container app!</p>
    <a href="/reset">Reset counter</a>
    """

@app.route('/reset')
def reset():
    r.set('visit_count', 0)
    return '<p>Counter reset! <a href="/">Go back</a></p>'

@app.route('/health')
def health():
    return jsonify({"status": "ok", "redis": "connected"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
