from flask import Flask
from redis import Redis
import os
app = Flask(__name__)
redis_client = Redis(host=os.getenv("REDIS_HOST"), port=6379)

@app.route('/')
def hello_world():
    return 'CoderCo Containers Session!'
@app.route('/count')
def visit_count():
    count = redis_client.incr('visits')
    return f"Visit count: {count}" 

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)