# Chester Travels Translator

A Flask-based web application that extracts text from uploaded images using Azure Computer Vision and translates it into multiple languages using Azure Translator service.

## Description

Chester Travels Translator is a travel companion app that helps travelers understand foreign signage by allowing them to upload photos of text and get real-time translations. The app uses Azure Cognitive Services to perform optical character recognition (OCR) on images and translate the extracted text into various languages.

## Features

- Upload images containing text (signs, menus, etc.)
- Automatic text extraction using Azure Computer Vision OCR
- Translation to multiple languages: English, Chinese (Simplified/Traditional), French, German, Italian, Japanese, Korean, Portuguese, Spanish
- Responsive web interface with modern design
- Modal-based result display
- Support for common image formats (JPG, PNG, GIF)

## Prerequisites

- Python 3.6+
- Azure Cognitive Services account with:
  - Computer Vision service
  - Translator service
- Valid subscription keys and endpoint URLs for both services

## Installation

1. Clone or download this repository.

2. Install the required Python packages:
   ```
   pip install flask azure-ai-vision-imageanalysis azure-ai-translation-text azure-core
   ```

3. Configure your Azure Cognitive Services credentials in `.env.json`:
   ```json
   {
       "VISION_ENDPOINT": "https://your-vision-resource.cognitiveservices.azure.com/",
       "VISION_KEY": "your-vision-subscription-key",
       "TRANSLATOR_ENDPOINT": "https://api.cognitive.microsofttranslator.com/",
       "TRANSLATOR_KEY": "your-translator-subscription-key",
       "TRANSLATOR_REGION": "your-translator-region"
   }
   ```

## Usage

1. Run the Flask application:
   ```
   flask --app app run
   ```

2. Open your web browser and navigate to `http://127.0.0.1:5000/`

3. Select your target language from the dropdown menu

4. Click "Upload Photo" and select an image file containing text

5. View the translated text in the modal popup

## How It Works

1. **Image Upload**: Users upload an image file through the web interface
2. **Text Extraction**: Azure Computer Vision analyzes the image and extracts readable text using OCR
3. **Translation**: The extracted text is sent to Azure Translator service for conversion to the selected language
4. **Display**: Translated text is shown in a modal dialog on the webpage

## Configuration

Environment variables are loaded from `.env.json`:

- `VISION_ENDPOINT`: Your Azure Computer Vision endpoint URL
- `VISION_KEY`: Your Azure Computer Vision subscription key
- `TRANSLATOR_ENDPOINT`: Your Azure Translator endpoint URL
- `TRANSLATOR_KEY`: Your Azure Translator subscription key
- `TRANSLATOR_REGION`: Your Azure Translator service region

Ensure `.env.json` is in the root directory and add it to `.gitignore` to avoid committing sensitive credentials.

## Dependencies

- Flask: Web framework
- Azure AI Vision Image Analysis: For OCR text extraction
- Azure AI Translation Text: For text translation
- Azure Core: For Azure service authentication
- Tailwind CSS (via CDN): For styling
- jQuery (via CDN): For JavaScript interactions

## Supported Languages

- English (en)
- Chinese Simplified (zh-Hans)
- Chinese Traditional (zh-Hant)
- French (fr)
- German (de)
- Italian (it)
- Japanese (ja)
- Korean (ko)
- Portuguese (pt)
- Spanish (es)

## Contributing

Feel free to submit issues and enhancement requests.

## License

This project is open source. Please check the license file if available.
