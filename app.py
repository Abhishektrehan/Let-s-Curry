import os
import csv
import json
from io import StringIO
from datetime import datetime
from urllib.request import Request, urlopen
from xml.etree.ElementTree import Element, SubElement, tostring

from flask import Flask, Response, abort, render_template, request, url_for
from products import PRODUCTS
from recipes import IDEAS
from company import STORY, APPROACH, TEAM

app = Flask(__name__)
app.config.update(
    SITE_URL=os.environ.get("SITE_URL", "https://letscurry.org").rstrip("/"),
    BUSINESS_EMAIL=os.environ.get("BUSINESS_EMAIL", ""),
    BUSINESS_PHONE=os.environ.get("BUSINESS_PHONE", ""),
    BUSINESS_LOCATION=os.environ.get("BUSINESS_LOCATION", ""),
    SOCIAL_URL=os.environ.get("SOCIAL_URL", ""),
    LINKEDIN_URL=os.environ.get("LINKEDIN_URL", ""),
    INSTAGRAM_URL=os.environ.get("INSTAGRAM_URL", ""),
    FACEBOOK_URL=os.environ.get("FACEBOOK_URL", ""),
    GOOGLE_SITE_VERIFICATION=os.environ.get("GOOGLE_SITE_VERIFICATION", ""),
    ANALYTICS_ID=os.environ.get("ANALYTICS_ID", ""),
)

ENQUIRY_TYPES = ["Product enquiry", "Request a sample", "Arrange a kitchen trial",
                 "Distributor partnership", "General business enquiry"]


@app.context_processor
def site_context():
    social_links = [(label, app.config[key]) for label, key in
                    (("LinkedIn", "LINKEDIN_URL"), ("Instagram", "INSTAGRAM_URL"),
                     ("Facebook", "FACEBOOK_URL"), ("Social media", "SOCIAL_URL"))
                    if app.config[key]]
    return {"enquiry_types": ENQUIRY_TYPES, "catalogue": PRODUCTS, "all_ideas": IDEAS,
            "canonical": app.config["SITE_URL"] + request.path,
            "copyright_year": datetime.now().year, "social_links": social_links,
            "business_email": app.config["BUSINESS_EMAIL"],
            "business_phone": app.config["BUSINESS_PHONE"],
            "business_location": app.config["BUSINESS_LOCATION"],
            "social_url": app.config["SOCIAL_URL"]}


@app.get("/")
def home():
    return render_template("home.html", products=list(PRODUCTS.values()))


@app.get("/products/")
def products():
    return render_template("products.html", products=list(PRODUCTS.values()))


@app.get("/products/<slug>/")
def product(slug):
    item = PRODUCTS.get(slug)
    if not item:
        abort(404)
    related = [idea for idea in IDEAS if idea["product"] == slug]
    return render_template("product.html", product=item, related=related)


@app.get("/kitchen-ideas/")
def ideas():
    return render_template("ideas.html", ideas=IDEAS)


@app.get("/kitchen-ideas/<slug>/")
def idea(slug):
    item = next((x for x in IDEAS if x["slug"] == slug), None)
    if not item:
        abort(404)
    return render_template("idea.html", idea=item)


@app.get("/about/")
def about():
    return render_template("about.html", story=STORY, approach=APPROACH, team=TEAM)


def send_email(to, subject, text, reply_to=None):
    """Send a transactional email through Brevo over HTTPS."""
    sender = os.environ.get("MAIL_FROM")
    api_key = os.environ.get("BREVO_API_KEY")
    if not sender or not api_key:
        raise RuntimeError("Brevo email delivery is not configured")
    data = {
        "sender": {"email": sender, "name": "Let’s Curry"},
        "to": [{"email": to}],
        "subject": subject,
        "textContent": text,
    }
    if reply_to:
        data["replyTo"] = {"email": reply_to}
    req = Request(
        "https://api.brevo.com/v3/smtp/email",
        data=json.dumps(data).encode("utf-8"),
        headers={"api-key": api_key, "Content-Type": "application/json"},
        method="POST",
    )
    with urlopen(req, timeout=20) as response:
        response.read()


def deliver_enquiry(form):
    """Deliver to the business inbox and attempt a customer acknowledgement."""
    recipient = app.config["BUSINESS_EMAIL"]
    if not recipient:
        raise RuntimeError("Business email delivery is not configured")
    body = "\n".join(f"{key}: {form.get(key, '')}" for key in
                     ("name", "company", "email", "location", "enquiry", "product", "message"))
    send_email(recipient, "Let’s Curry business enquiry", body, form["email"])
    try:
        send_email(form["email"], "Your Let’s Curry enquiry",
                   "Thank you for contacting Let’s Curry. Our team has received your enquiry.")
    except (OSError, RuntimeError, ValueError):
        app.logger.exception("Enquiry received but acknowledgement delivery failed")
        return False
    return True


@app.route("/contact/", methods=["GET", "POST"])
def contact():
    selected = request.values.get("product", "")
    if selected not in PRODUCTS:
        selected = next((k for k, v in PRODUCTS.items() if v["name"] == selected), "")
    if request.method == "POST":
        form = request.form
        required = ("name", "company", "email", "message")
        if not all(form.get(k, "").strip() for k in required) or "@" not in form.get("email", ""):
            return render_template("contact.html", selected=selected, form=form,
                                   error="Please complete the required fields with a valid email."), 400
        try:
            acknowledged = deliver_enquiry(form)
        except (OSError, RuntimeError, ValueError):
            app.logger.exception("Enquiry delivery failed")
            return render_template("contact.html", selected=selected, form=form,
                                   error="We couldn’t complete delivery. Please try again later."), 503
        return render_template("contact.html", selected="", sent=True, acknowledged=acknowledged)
    return render_template("contact.html", selected=selected)


@app.get("/privacy/")
def privacy():
    return render_template("privacy.html")


@app.get("/robots.txt")
def robots():
    return Response("User-agent: *\nAllow: /\nSitemap: " + app.config["SITE_URL"] + "/sitemap.xml\n",
                    mimetype="text/plain")


@app.get("/sitemap.xml")
def sitemap():
    paths = [url_for(endpoint) for endpoint in ("home", "products", "ideas", "about", "contact", "privacy")]
    paths += [url_for("product", slug=slug) for slug in PRODUCTS]
    paths += [url_for("idea", slug=item["slug"]) for item in IDEAS]
    root = Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    for path in paths:
        SubElement(SubElement(root, "url"), "loc").text = app.config["SITE_URL"] + path
    return Response(tostring(root, encoding="utf-8", xml_declaration=True), mimetype="text/xml")


@app.get("/catalogue.csv")
def catalogue_download():
    output = StringIO(newline="")
    writer = csv.writer(output)
    writer.writerow(["Product", "Category", "Description", "Flavour", "Suggested applications"])
    for item in PRODUCTS.values():
        writer.writerow([item["name"], item["category"], item["summary"], item["flavour"],
                         "; ".join(item["applications"])])
    return Response(output.getvalue(), mimetype="text/csv",
                    headers={"Content-Disposition": 'attachment; filename="lets-curry-catalogue.csv"'})


@app.errorhandler(404)
def missing(_):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True)
