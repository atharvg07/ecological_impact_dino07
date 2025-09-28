# api/index.py

from nuclear import app   # adjust the import path if your nuclear.py is elsewhere

# This allows Vercel or any WSGI server to discover and run `app`
if __name__ == "__main__":
    # Local development: starts the Flask dev server
    app.run(host="0.0.0.0", port=5000)
