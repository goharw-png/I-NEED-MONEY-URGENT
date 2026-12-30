from flask import Flask, render_template, request

app = Flask(__name__)

IDEAS = {
    "Food": ("Restaurant social media promotion", "Create a sample menu reel using free editing tools."),
    "Digital": ("Local business poster design", "Make a sample poster for a local shop."),
    "Education": ("Peer tutoring", "Prepare a short lesson and offer it to people you know."),
    "Services": ("Local business listing support", "Help a shop organize its public business information."),
    "Creative": ("Short video editing", "Create a sample video using your own or licensed footage.")
}

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    location = ""
    if request.method == "POST":
        location = request.form.get("location", "").strip()[:100]
        category = request.form.get("category", "Digital")
        title, step = IDEAS.get(category, IDEAS["Digital"])
        result = {"title": title, "step": step}
    return render_template("index.html", result=result, location=location, categories=IDEAS)

@app.get("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
