# Website setup

## Enquiries

Set these environment variables on the Flask hosting service to enable delivery.

| Variable | Value |
| --- | --- |
| BUSINESS_EMAIL | Approved business inbox |
| BUSINESS_PHONE | Approved phone number |
| BUSINESS_LOCATION | Approved business location |
| SOCIAL_URL | Approved social profile URL |
| LINKEDIN_URL | Approved LinkedIn page URL |
| INSTAGRAM_URL | Approved Instagram page URL |
| FACEBOOK_URL | Approved Facebook page URL |
| BREVO_API_KEY | Brevo transactional email API key |
| MAIL_FROM | Sender address verified in Brevo |

The form sends the enquiry to the business inbox through Brevo’s HTTPS API and attempts an acknowledgement to the customer. Use an API key from Brevo, not an SMTP key. Without the required settings it reports a delivery error. Confirm delivery with the business inbox after configuration.

In Render, set `BREVO_API_KEY`, `MAIL_FROM` and `BUSINESS_EMAIL` in the service environment, then redeploy. Verify the sender in Brevo first. Check Brevo’s transactional email logs and the recipient inboxes after a live enquiry.

GitHub Pages links to the Render contact page for submissions. Keep the Render service running for enquiries.

## Content

Edit product records in `products.py`. The `_details` mapping supplies categories, flavour profiles and suggested applications. Set the pack, preparation, ingredients, allergens, storage and specification fields from approved records. A specification filename should refer to a file in `static/`.

Edit `IDEAS` in `recipes.py` to add recipes. Each record creates a card and detail page. Review the suggested quantities, preparation times and portions with a chef. Add an optional `video` filename for an MP4 in `static/` and a `menu_idea` for a menu suggestion. Replace generated imagery with approved photographs when supplied. Team profiles, business history and the approved privacy notice still require business input.

## Discovery

The default canonical domain is `https://letscurry.org`. Set `SITE_URL` if the canonical address changes. The app serves `/sitemap.xml` and `/robots.txt`.

Set `GOOGLE_SITE_VERIFICATION` to the verification token supplied by Google Search Console. Verify the official domain in Search Console and submit the sitemap after the domain is connected.

Set `ANALYTICS_ID` to the approved Google Analytics measurement ID to enable analytics. Confirm the business’s consent and privacy requirements before enabling it.

Connect the domain in the hosting dashboard and apply the DNS records supplied by the host. Domain ownership and DNS access are required. Avoid publishing both Render and Pages as separate canonical sites.

For static exports, set these variables in the build environment before running `python freeze.py`.

## Responsive checks

With Node 22+, Chrome and the Python virtual environment installed, run
`node scripts/responsive-audit.mjs` from the project root. The audit opens each
sitemap page at 360, 390, 768, 1024, 1366 and 1920 pixels and checks overflow,
headings, image alternatives, form labels, page metadata and the mobile menu.
Set `CHROME_PATH` and `PROJECT_PYTHON` if your executables are elsewhere.
Review keyboard use, screen readers and real mobile connection performance
separately before launch.
