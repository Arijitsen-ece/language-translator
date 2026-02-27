from flask import Flask, render_template, request
from deep_translator import GoogleTranslator
from gtts import gTTS
import os
import time

app = Flask(__name__)

# Language list for dropdown
languages = {
    "English": "en",
    "Hindi": "hi",
    "Bengali": "bn",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Japanese": "ja",
    "Chinese": "zh-cn"
}


@app.route("/", methods=["GET", "POST"])
def index():
    translated_text = ""
    audio_file = None

    if request.method == "POST":
        text = request.form["text"]
        src_lang = request.form["src"]
        dest_lang = request.form["dest"]

        try:
            # Translate text
            translated_text = GoogleTranslator(
                source=src_lang,
                target=dest_lang
            ).translate(text)

            # Create static folder if not exist
            os.makedirs("static", exist_ok=True)

            # Delete previous audio files to avoid storage clutter
            for f in os.listdir("static"):
                if f.startswith("output_"):
                    os.remove(os.path.join("static", f))

            # Create a NEW filename each time to avoid browser caching
            filename = f"output_{int(time.time())}.mp3"
            filepath = os.path.join("static", filename)

            # Generate speech
            tts = gTTS(translated_text, lang=dest_lang)
            tts.save(filepath)

            audio_file = filename

        except Exception as e:
            translated_text = "Translation Failed. Please try again."

    return render_template(
        "index.html",
        translated_text=translated_text,
        languages=languages,
        audio_file=audio_file
    )


if __name__ == "__main__":
    app.run(debug=True)
