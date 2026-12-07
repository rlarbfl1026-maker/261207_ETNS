"""할 일 웹앱 (Flask)

서버는 화면(HTML)만 보내 주고, 할 일 데이터는 브라우저의 localStorage에 저장합니다.
서버가 파일에 쓰지 않으므로 Vercel처럼 파일 시스템이 읽기 전용인 환경에서도 동작합니다.
"""
import os

from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


if __name__ == "__main__":
    # 기본 포트는 5000이며, PORT 환경 변수로 바꿀 수 있습니다.
    port = int(os.environ.get("PORT", 5000))
    app.run(host="127.0.0.1", port=port, debug=True)
