import os, base64, json, requests
from flask import Flask, render_template, request, flash
from azure.core.credentials import AzureKeyCredential
from azure.core.exceptions import HttpResponseError




app = Flask(__name__)
app.config.from_file(".env.json", load=json.load)
app.secret_key = os.urandom(24)

# Define Cognitive Services variables
vision_key = app.config['VISION_KEY']
vision_endpoint = app.config['VISION_ENDPOINT']
translator_key = app.config['TRANSLATOR_KEY']
translator_endpoint = app.config['TRANSLATOR_ENDPOINT']
translator_region = app.config['TRANSLATOR_REGION']

@app.route("/", methods=["GET", "POST"])
def index():
    language="en"

    if request.method == "POST":
        language = request.form["language"]

        # Display the image that was uploaded
        image = request.files["file"]
        uri = "data:;base64," + base64.b64encode(image.read()).decode("utf-8")
        image.seek(0)

        # Use the Computer Vision service to extract text from the image
        lines = extract_text(vision_endpoint, vision_key, image=image)
        
        # Use the Translator service to translate text extracted from the image
        translated_lines = translate_text(translator_endpoint, translator_region, translator_key, lines, language)

        # Flash the translated text
        for translated_line in translated_lines:
            flash(translated_line)

    else:
        # Display a placeholder image
        uri = "/static/placeholder.png"

    return render_template("index.html", image_uri=uri, language=language)

# Function that extracts text from images
def extract_text(endpoint, key, image):
    from azure.ai.vision.imageanalysis import ImageAnalysisClient
    from azure.ai.vision.imageanalysis.models import VisualFeatures
    
    try:
        client = ImageAnalysisClient(
            endpoint=endpoint,
            credential=AzureKeyCredential(key))
        lines = []
        result = client.analyze(
            image_data=image,
            visual_features=[VisualFeatures.READ]
        )
        
        if result.read is not None:
            for line in result.read.blocks[0].lines:
                text = ' '.join([word.text for word in line.words])
                lines.append(text)
                
        return lines
            
    except HttpResponseError as e:
        print(f"Status code: {e.status_code}")
        print(f"Reason: {e.reason}")
        print(f"Message: {e.error.message}")

# Function that translates text into a specified language
def translate_text(endpoint, region, key, lines, language):
    from azure.ai.translation.text import TextTranslationClient
    
    try:
        credential = AzureKeyCredential(key)
        text_translator = TextTranslationClient(credential=credential, region=region)
        
        response = text_translator.translate(body=lines, to_language=[language])
        translation = response[0] if response else None
        
        translated_lines = []
        if translation:
            for texts in translation.translations:
                translated_lines.append(texts.text)
                
        return translated_lines
    except HttpResponseError as exception:
        if exception.error is not None:
            print(f"Error Code: {exception.error.code}")
            print(f"Message: {exception.error.message}")
