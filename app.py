# from flask import Flask, render_template, jsonify
# import pyperclip
# from googletrans import Translator

# app = Flask(__name__)
# translator = Translator()

# @app.route("/")
# def index():
#     return render_template("index.html")

# @app.route("/get_clipboard_translation")
# def get_translation():
#     try:
#         text = pyperclip.paste()
#         translated = translator.translate(text, dest='en').text
#         return jsonify({'translated': translated})
#     except Exception as e:
#         return jsonify({'translated': f"Error: {str(e)}"})

# if __name__ == "__main__":
#     app.run(debug=True)
from flask import Flask, jsonify, request, send_from_directory
import pyperclip
from googletrans import Translator
from datetime import datetime

app = Flask(__name__)
translator = Translator()

@app.route('/')
def index():
    return send_from_directory('static', 'index.html')

@app.route('/static/<path:path>')
def static_file(path):
    return send_from_directory('static', path)

@app.route("/get_clipboard_translation")
def get_translation():
    from_lang = request.args.get('from', 'auto')
    to_lang = request.args.get('to', 'en')
    try:
        text = pyperclip.paste()
        translated = translator.translate(text, src=from_lang, dest=to_lang).text
        timestamp = datetime.now().strftime("%H:%M:%S")
        return jsonify({'translated': translated, 'timestamp': timestamp})
    except Exception as e:
        return jsonify({'translated': f"Error: {str(e)}", 'timestamp': datetime.now().strftime("%H:%M:%S")})

if __name__ == "__main__":
    app.run(debug=True)
