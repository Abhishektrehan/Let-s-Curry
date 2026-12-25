# Website setup

## Enquiries

Set these environment variables on the Flask hosting service to enable delivery.

| Variable | Value |
| --- | --- |
| BUSINESS_EMAIL | Approved business inbox |
| BUSINESS_PHONE | Approved phone number |
| BUSINESS_LOCATION | Approved business location |
| SOCIAL_URL | Approved social profile URL |
| MAIL_HOST | Business email provider’s SMTP host |
| MAIL_PORT | Provider’s SMTP SSL port, default 465 |
| MAIL_FROM | Approved sender address |
| MAIL_USER | Mail account username |
| MAIL_PASSWORD | Mail account password |

The form sends the enquiry to the business inbox and attempts an acknowledgement to the customer. Without mail settings it reports a delivery error. Confirm delivery with the business inbox after configuration.

GitHub Pages links to the Render contact page for submissions. Keep the Render service running for enquiries.

## Content

Edit product records in `products.py`. The `_details` mapping supplies categories, flavour profiles and suggested applications. Set the pack, preparation, ingredients, allergens, storage and specification fields from approved records. A specification filename should refer to a file in `static/`.

Edit `IDEAS` in `app.py` to add recipes. Add approved ingredient quantities, preparation time and portions when available. Replace generated imagery with approved photographs when supplied. Team profiles, business history and the approved privacy notice still require business input.

## Discovery

The default canonical domain is `https://letscurry.org`. Set `SITE_URL` if the canonical address changes. The app serves `/sitemap.xml` and `/robots.txt`.

Set `GOOGLE_SITE_VERIFICATION` to the verification token supplied by Google Search Console. Verify the official domain in Search Console and submit the sitemap after the domain is connected.

Set `ANALYTICS_ID` to the approved Google Analytics measurement ID to enable analytics. Confirm the business’s consent and privacy requirements before enabling it.

Connect the domain in the hosting dashboard and apply the DNS records supplied by the host. Domain ownership and DNS access are required. Avoid publishing both Render and Pages as separate canonical sites.

For static exports, set these variables in the build environment before running `python freeze.py`.
