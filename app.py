
from flask import Flask, request, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return "<h1>사주 상담 서비스 - Vercel 배포 버전</h1><p>여기서 사주 상담 로직을 연결하면 됩니다.</p>"

if __name__ == "__main__":
    app.run()
