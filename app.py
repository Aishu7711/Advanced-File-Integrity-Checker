from flask import Flask, render_template, request
import hashlib

app = Flask(__name__)


# Function to calculate SHA-256 hash
def calculate_sha256(file):
    sha256 = hashlib.sha256()

    while chunk := file.read(4096):
        sha256.update(chunk)

    return sha256.hexdigest()


@app.route("/", methods=["GET", "POST"])
def home():

    hash1 = None
    hash2 = None
    result = None

    if request.method == "POST":

        file1 = request.files["file1"]
        file2 = request.files["file2"]

        if file1 and file2:

            hash1 = calculate_sha256(file1)

            file2.seek(0)

            hash2 = calculate_sha256(file2)

            if hash1 == hash2:
                result = "✅ Files Match! Integrity Verified."

            else:
                result = "❌ Files Are Different! Integrity Failed."

    return render_template(
        "home.html",
        hash1=hash1,
        hash2=hash2,
        result=result
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)