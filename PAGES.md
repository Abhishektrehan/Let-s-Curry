# GitHub Pages

The workflow in `.github/workflows/pages.yml` exports the public pages with Frozen-Flask and deploys them to GitHub Pages on pushes to `main`.

In the repository, open Settings → Pages and select GitHub Actions as the source. Commit and push the changes to `main`, or run the Pages workflow manually from Actions.

To export locally, install the project requirements and `Frozen-Flask`, then run `python freeze.py`. The generated site is in `build/`.

The static contact page links to the Render site for enquiries. Flask handles form submissions on Render. Update the link in `templates/contact.html` if the Render address changes.
