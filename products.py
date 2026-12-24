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

