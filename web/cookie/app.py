import os
from flask import Flask, request, make_response, render_template

app = Flask(__name__)

# Renderでは環境変数FLAGを使用
# ローカル環境では右側のFlagを使用
FLAG = os.environ.get("FLAG", "flag{local_cookie_test}")


@app.route("/")
def index():
    role = request.cookies.get("role")

    if role is None:
        response = make_response(render_template("index.html"))
        response.set_cookie("role", "user")
        return response

    return render_template("index.html")


@app.route("/admin")
def admin():
    role = request.cookies.get("role")

    if role == "admin":
        return render_template("admin.html", flag=FLAG)

    return "Access Denied", 403


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)