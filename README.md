# Flask + Bootstrap Starter Repo

This repository contains a minimal Flask web application that serves a Bootstrap‑styled front‑end and provides a simple `/predict` endpoint.

## Files Overview

- **index.html** – The front‑end page. It loads Bootstrap from a CDN, displays a heading, and includes a form that sends a POST request to `/predict` via JavaScript.
- **app.py** – The Flask backend. It serves `index.html` at the root route and implements the `/predict` endpoint. The provided code snippet `print("Hello from Flask backend!")` is placed inside the root route to demonstrate server‑side logging.
- **requirements.txt** – Lists the Python dependencies (currently only Flask).
- **README.md** – This documentation.

## Getting Started

1. **Clone the repository**
   ```bash
   git clone <repo-url>
   cd <repo-directory>
   ```

2. **Create a virtual environment and install dependencies**
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows use `venv\Scripts\activate`
   pip install -r requirements.txt
   ```

3. **Run the Flask app**
   ```bash
   python app.py
   ```
   The server will start in debug mode and listen on `http://127.0.0.1:5000/`.

4. **Open the front‑end**
   Visit `http://127.0.0.1:5000/` in your browser. You should see a Bootstrap‑styled page with a heading that says **"Hello from Flask backend!"**.

5. **Test the `/predict` endpoint**
   - Enter any text into the input field and click **Predict**.
   - The JavaScript code sends the data to `/predict`, which returns a JSON response echoing the input.
   - The response message is displayed below the form.

## Customisation

- **Add real prediction logic**: Replace the placeholder code inside the `predict` function with your model inference.
- **Styling**: Modify `index.html` or add additional CSS files as needed.
- **Deploy**: When ready for production, disable `debug=True` and consider using a production server such as Gunicorn.

---

Enjoy building your Flask + Bootstrap application!
