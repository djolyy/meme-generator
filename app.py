import io
import os
import base64
import socket
from flask import Flask, render_template, request
from PIL import Image, ImageDraw, ImageFont

app = Flask(__name__)

def docker_info():
    return {
        "v_dockerju": os.path.exists("/.dockerenv"),
        "hostname": socket.gethostname(),
    }


def narisi_tekst(draw, tekst, sirina_slike, y, font):
    tekst = tekst.upper()
    okvir = draw.textbbox((0, 0), tekst, font=font, stroke_width=3)
    sirina_teksta = okvir[2] - okvir[0]
    x = (sirina_slike - sirina_teksta) / 2
    draw.text((x, y), tekst, font=font, fill="white",
              stroke_width=3, stroke_fill="black")


@app.route("/")
def index():
    return render_template("index.html", **docker_info())


@app.route("/generate", methods=["POST"])
def generate():
    
    datoteka = request.files["image"]
    zgornji = request.form.get("top_text", "")
    spodnji = request.form.get("bottom_text", "")

    slika = Image.open(datoteka.stream).convert("RGB")
    draw = ImageDraw.Draw(slika)
    font = ImageFont.load_default(size=slika.width // 10)

    narisi_tekst(draw, zgornji, slika.width, 10, font)

    okvir = draw.textbbox((0, 0), spodnji.upper(), font=font, stroke_width=3)
    y_spodaj = slika.height - okvir[3] - 20
    narisi_tekst(draw, spodnji, slika.width, y_spodaj, font)

    buffer = io.BytesIO()
    slika.save(buffer, "JPEG")
    slika_b64 = base64.b64encode(buffer.getvalue()).decode()
    return render_template("result.html", slika=slika_b64, **docker_info())


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)