from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def hello():
    version = os.getenv('VERSION', 'v1.0')
    return f'''
    <h1>🚀 CI/CD Demo</h1>
    <p><strong>Version:</strong> {version}</p>
    <p><strong>Status:</strong> ✅ Running!</p>
    <p>这是我的第一个CI/CD项目</p>
    '''

@app.route('/health')
def health():
    return {'status': 'healthy'}, 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
