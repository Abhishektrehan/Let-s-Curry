"""Editable product catalogue. Replace descriptions and specs with approved records."""
_records = [
    ('tomato-makhani','Tomato Makhani','Velvety, buttery richness. Your signature curries start here.','A smooth, gently spiced tomato base for a familiar menu favourite.'),
    ('onion-tomato-gravy','Onion Tomato Gravy','One hearty base, endless dishes. Less chopping, more serving.','A dependable starting point for curries and daily kitchen preparation.'),
    ('szechwan-sauce','Szechwan Sauce','Bold heat, big flavour. Give every wok toss a fiery kick.','Bring a warming chilli kick to noodles, vegetables and wok dishes.'),
    ('korean-bbq-sauce','Korean BBQ Sauce','Sweet, smoky, sticky. The glaze that brings diners back.','A glossy, savoury finish for grilled dishes and kitchen specials.'),
    ('green-chutney','Green Chutney','Fresh, zesty, vibrant. The bright punch every starter craves.','A fresh-tasting accompaniment for snacks, wraps and plated dishes.'),
    ('dal-makhani','Dal Makhani','Slow-simmered comfort, creamy to the last spoon. Heat, garnish, impress.','A hearty classic with a mellow, rounded flavour.'),
]
PRODUCTS = {slug: {'slug':slug,'name':name,'summary':summary,'description':description,'number':f'{i:02d}', 'category':'CURRIES & SAUCES', 'pack':'Pack size: add approved specification','ingredients':'Ingredients: add approved product record','allergens':'Allergens: confirm from approved product record','storage':'Storage and shelf life: follow the approved product record'} for i,(slug,name,summary,description) in enumerate(_records,1)}

# Suggested menu applications. Technical details require the approved product sheet.
_details = {
    "tomato-makhani": ("Curry bases and gravies", "Smooth, rich tomato and butter notes", ["Butter-style curries", "Vegetable curries"]),
    "onion-tomato-gravy": ("Curry bases and gravies", "Savoury onion and tomato", ["Restaurant curries", "Vegetable gravies"]),
    "szechwan-sauce": ("Global sauces", "Chilli and garlic heat", ["Stir-fried noodles", "Wok vegetables"]),
    "korean-bbq-sauce": ("Global sauces", "Sweet, smoky and sticky", ["Grilled dishes", "Barbecue glazes"]),
    "green-chutney": ("Chutneys and accompaniments", "Fresh, bright herb notes", ["Starter dips", "Wraps and snacks"]),
    "dal-makhani": ("Ready-to-serve solutions", "Creamy, earthy lentil richness", ["Dal with rice", "Dal with flatbread"]),
}
for slug, product in PRODUCTS.items():
    category, profile, applications = _details[slug]
    product.update(category=category, flavour=profile, applications=applications,
                   image=f"{slug}-palette.jpg", preparation=None, specification=None,
                   pack=None, ingredients=None, allergens=None, storage=None,
                   packaging_image=None, application_image=None)

# Illustrative finished dishes. Add approved packaging filenames when supplied.
for slug, image in {
    "tomato-makhani": "finished-tomato-curry.jpg",
    "szechwan-sauce": "szechwan-noodles.jpg",
    "green-chutney": "samosa-chutney.jpg",
}.items():
    PRODUCTS[slug]["application_image"] = image

