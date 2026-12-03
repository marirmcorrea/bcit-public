from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import parse_qsl
from html import escape
from pathlib import Path

GUESTBOOK_FILE = Path("guestbook.html")

FORM = """
<form action="/sign" method="POST">
    <p>
        <label>Name:</label>
        <input type="text" name="name" required>
    </p>
    <p>
        <label>Message:</label>
        <textarea name="message" required></textarea>
    </p>
    <button type="submit">Sign Guestbook</button>
</form>
"""

def read_entries():
    if GUESTBOOK_FILE.exists():
        return GUESTBOOK_FILE.read_text(encoding="utf-8")
    return ""

class GuestbookHandler(BaseHTTPRequestHandler):
    def send_html(self, html):
        """Send a successful HTML response."""
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(html.encode("utf-8"))

    def do_GET(self):
        if self.path != "/":
            self.send_error(404)
            return

        entries = read_entries()

        if entries == "":
            entries = "<p>No entries yet.</p>"

        page = f"""
        <!DOCTYPE html>
        <html>
        <body>
            <h1>Class Guestbook</h1>
            {entries}
            <h2>Add an entry</h2>
            {FORM}
        </body>
        </html>
        """

        self.send_html(page)

    def do_POST(self):
        if self.path != "/sign":
            self.send_error(404)
            return

        # TODO 2: Read the Content-Length header and read that many bytes from the request body.
        content_length = int(self.headers["Content-Length"])
        body = self.rfile.read(content_length).decode("utf-8")

        # TODO 3: Parse body with dict(parse_qsl(body)). Extract and escape both values.
        form_data = dict(parse_qsl(body))
        name = escape(form_data.get("name", ""))
        message = escape(form_data.get("message", ""))

        # TODO 4: Build the HTML entry using name and message, ending with "\n".
        entry = f"<p><strong>{name}</strong>: {message}</p>\n"

        # TODO 5: Read the previous entries, add the new entry, and write to GUESTBOOK_FILE.
        previous_entries = read_entries()
        GUESTBOOK_FILE.write_text(previous_entries + entry, encoding="utf-8")

        self.send_html("""
        <!DOCTYPE html>
        <html>
        <body>
            <h1>Thanks for signing the guestbook!</h1>
            <a href="/">Back to guestbook</a>
        </body>
        </html>
        """)

server = HTTPServer(("localhost", 3000), GuestbookHandler)
print("Open http://localhost:3000 in your browser")
server.serve_forever()