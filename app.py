from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello World! My Python web service is officially live!"

if __name__ == '__main__':
    # Cloud providers give us a dynamic port via environment variables
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
