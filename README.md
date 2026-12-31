=======
# Let-s-Curry
>>>>>>> 9b85686bb399415b38b2437c1ef4cc85d9bc3733
# Let’s Curry website

A responsive Flask website based on the supplied build guide. It includes Home, Our Products, six product detail pages, Kitchen Ideas, three kitchen idea pages, About Us, Contact, and Privacy.

## Run locally

This project uses Python and Flask. Do not run `npm install` here: there is no `package.json` because the site has no Node.js build step.

First install Python 3 from https://www.python.org/downloads/windows/ (enable the Python launcher during setup), then open a new PowerShell window in this folder and run:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
py app.py
```

Open http://127.0.0.1:5000.

## Product catalogue

Edit `products.py`. Each entry has a slug, product name, short summary, description, and specification fields. Replace the specification prompts with Let’s Curry’s approved pack, preparation, ingredient, allergen, storage, and shelf-life records before publishing. Do not infer allergen or shelf-life information.

## Before launch

- Replace illustrative stock images with approved, correctly labelled product and team photographs.
- Add the approved logo, brand colours, typography, company story, and team profiles.
- Confirm product facts, market availability, contact details, and privacy notice.
- Connect the enquiry form in `app.py` to the team’s approved email or CRM service. It currently validates and displays a demo confirmation without sending email.
- Add production configuration, HTTPS, backups, monitoring, and run accessibility and performance checks.

Product data lives in Python as requested. For a small first release, `products.py` is the backend data source; Flask renders its records into the public catalogue and product pages.
=======
# Let-s-Curry
>>>>>>> 9b85686bb399415b38b2437c1ef4cc85d9bc3733
