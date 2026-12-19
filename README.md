# Imagga Image Recognition

A **Flask** web application that lets users upload an image from the browser and analyze it using the **Imagga API v2** to return the top 5 detected tags along with their confidence percentages.

## Features

- Simple web interface for selecting and uploading images from the browser.
- Integration with the Imagga API `POST /v2/uploads` and `GET /v2/tags` endpoints.
- Displays the selected file name before submission.
- Returns a JSON response with the **top 5 tags** (in English) and their confidence score formatted to two decimal places.
- Loads API credentials from environment variables via `python-dotenv`.

## Tech Stack

- **Backend:** Python, Flask, `requests`, `python-dotenv`
- **Frontend:** HTML5, CSS3, JavaScript (Fetch API)
- **External Service:** [Imagga API v2](https://www.google.com/search?q=https%3A%2F%2Fimagga.com%2F)

## Project Structure

```text
imagga-image-recognition/
├── routes/
│   └── upload_image.py   # Blueprint with the POST /upload route and Imagga integration
├── static/
│   ├── css/
│   │   └── form.css      # UI styles
│   └── js/
│       └── upload.js     # Form submission and result rendering
├── templates/
│   └── index.html        # Main view
├── .gitignore
└── app.py                # Entry point and Flask app factory
```

## Prerequisites

- Python 3
- `pip`
- An [Imagga](https://www.google.com/search?q=https%3A%2F%2Fimagga.com%2F) account to obtain your `API Key` and `API Secret`.

## Installation & Configuration

1. **Clone the repository:**

   ```bash
   git clone https://github.com/Alvaro217-h/imagga-image-recognition.git
   cd imagga-image-recognition
   ```

2. **Create and activate a virtual environment (optional, recommended):**

   ```bash
   python -m venv venv
   ```

   On Linux / macOS:

   ```bash
   source venv/bin/activate
   ```

   On Windows:

   ```bash
   venv\Scripts\activate
   ```

3. **Install dependencies:**

   The repository does not currently include a `requirements.txt` file, so install the packages imported by the project manually:

   ```bash
   pip install flask python-dotenv requests
   ```

4. **Set up environment variables:**

   Create a `.env` file in the project root (already ignored in `.gitignore`) with your Imagga credentials:

   ```env
   IMAGGA_API_KEY=your_api_key
   IMAGGA_API_SECRET=your_api_secret
   ```

   If either variable is missing when starting the app, `routes/upload_image.py` raises `ValueError("Faltan variables de entorno")`.

## Usage

Run the Flask development server:

```bash
python app.py
```

The application runs in debug mode (`debug=True`). Open the URL printed by Flask in your browser (default: `http://127.0.0.1:5000`), select an image, and click **Analizar**.

## API Routes

| Method | Route | Description | Response |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | Renders the main interface (`templates/index.html`). | HTML |
| `POST` | `/upload` | Accepts an image (`multipart/form-data`, field `image`), uploads it to Imagga, and fetches its tags. | JSON |

### Example Response for `POST /upload`

**Success (`200 OK`):**

```json
[
  "dog (99.12%)",
  "pet (95.40%)",
  "mammal (94.85%)",
  "animal (92.10%)",
  "puppy (88.34%)"
]
```

*(Illustrative values showing the `<tag_en> (<confidence>%)` format returned by the backend.)*

**Upload error (`500 Internal Server Error`):**

```json
{
  "error": "Error en upload",
  "detalle": { }
}
```

### `curl` Example

```bash
curl -X POST http://127.0.0.1:5000/upload \
  -F "image=@path/to/your/image.jpg"
```

## Author

**Alvaro217-h** — [github.com/Alvaro217-h/imagga-image-recognition](https://github.com/Alvaro217-h/imagga-image-recognition)
