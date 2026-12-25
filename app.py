from flask import Flask, abort, render_template, request
from products import PRODUCTS

app = Flask(__name__)

IDEAS = [
    {"slug":"indian-curry", "title":"A comforting curry", "kind":"INDIAN CURRY", "product":"Tomato Makhani", "text":"Build a rich, mellow curry base, then finish with cream and herbs to suit your menu.", "steps":["Warm the Tomato Makhani base gently.","Add your chosen vegetables or protein and simmer until ready.","Finish to taste and serve with rice or warm bread."]},
    {"slug":"szechwan-noodles", "title":"A lively noodle bowl", "kind":"SAUCE APPLICATION", "product":"Szechwan Sauce", "text":"Bring a little heat and savoury depth to a quick wok-fried favourite.", "steps":["Cook noodles and prepare crisp vegetables.","Toss in a hot pan with Szechwan Sauce.","Finish with spring onion and serve straight away."]},
    {"slug":"green-chutney", "title":"A bright finishing touch", "kind":"DIP & FINISH", "product":"Green Chutney", "text":"Serve a fresh, herby chutney alongside snacks or use it to lift a sandwich and wrap menu.", "steps":["Spoon Green Chutney into a clean serving dish.","Pair with snacks, grilled dishes or wraps.","Keep chilled and follow the approved pack directions."]},
]

@app.get('/')
def home(): return render_template('home.html', products=list(PRODUCTS.values()))

@app.get('/products/')
def products(): return render_template('products.html', products=list(PRODUCTS.values()))

@app.get('/products/<slug>/')
def product(slug):
    item = PRODUCTS.get(slug)
    if not item: abort(404)
    return render_template('product.html', product=item)

@app.get('/kitchen-ideas/')
def ideas(): return render_template('ideas.html', ideas=IDEAS)

@app.get('/kitchen-ideas/<slug>/')
def idea(slug):
    item = next((x for x in IDEAS if x['slug'] == slug), None)
    if not item: abort(404)
    return render_template('idea.html', idea=item)

@app.get('/about/')
def about(): return render_template('about.html')

@app.route('/contact/', methods=['GET','POST'])
def contact():
    sent = False
    if request.method == 'POST':
        # Demo-safe endpoint: validate input and confirm receipt without pretending
        # an email was delivered. Configure an email provider before launch.
        required = ['name','company','email','message']
        if not all(request.form.get(k, '').strip() for k in required):
            return render_template('contact.html', error='Please complete the required fields.'), 400
        sent = True
    return render_template('contact.html', sent=sent)

@app.get('/privacy/')
def privacy(): return render_template('privacy.html')

@app.errorhandler(404)
def missing(_): return render_template('404.html'), 404

if __name__ == '__main__': app.run(debug=True)
