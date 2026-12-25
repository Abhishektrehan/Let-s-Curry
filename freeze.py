"""Export the public Flask pages for GitHub Pages."""
from flask_frozen import Freezer
from app import app, IDEAS
from products import PRODUCTS

app.config.update(FREEZER_RELATIVE_URLS=True, STATIC_EXPORT=True)
freezer = Freezer(app)


@freezer.register_generator
def product():
    for slug in PRODUCTS:
        yield {"slug": slug}


@freezer.register_generator
def idea():
    for item in IDEAS:
        yield {"slug": item["slug"]}


if __name__ == '__main__':
    freezer.freeze()
