import os

from google import genai

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    session,
    jsonify
)

from flask_sqlalchemy import SQLAlchemy

from flask_login import (
    LoginManager,
    UserMixin,
    login_user,
    logout_user,
    login_required,
    current_user
)

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

from config import Config


# =========================================
# APP CONFIGURATION
# =========================================

app = Flask(__name__)

app.config.from_object(Config)


# =========================================
# GEMINI AI CONFIGURATION
# =========================================

client = genai.Client(
    api_key=os.environ.get("GEMINI_API_KEY")
)


# =========================================
# DATABASE
# =========================================

db = SQLAlchemy(app)


# =========================================
# LOGIN MANAGER
# =========================================

login_manager = LoginManager()

login_manager.init_app(app)

login_manager.login_view = "login"


# =========================================
# USER MODEL
# =========================================

class User(UserMixin, db.Model):

    __tablename__ = "users"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    name = db.Column(
        db.String(100),
        nullable=False
    )

    email = db.Column(
        db.String(150),
        unique=True,
        nullable=False
    )

    password = db.Column(
        db.String(255),
        nullable=False
    )

    is_admin = db.Column(
        db.Boolean,
        default=False
    )

    created_at = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )


# =========================================
# CATEGORY MODEL
# =========================================

class Category(db.Model):

    __tablename__ = "categories"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    name = db.Column(
        db.String(100),
        nullable=False,
        unique=True
    )


# =========================================
# PRODUCT MODEL
# =========================================

class Product(db.Model):

    __tablename__ = "products"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    name = db.Column(
        db.String(255),
        nullable=False
    )

    description = db.Column(
        db.Text
    )

    price = db.Column(
        db.Numeric(10, 2),
        nullable=False
    )

    image = db.Column(
        db.String(500)
    )

    category_id = db.Column(
        db.Integer,
        db.ForeignKey("categories.id")
    )

    stock = db.Column(
        db.Integer,
        default=0
    )

    rating = db.Column(
        db.Numeric(2, 1),
        default=0.0
    )

    created_at = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )

    category = db.relationship(
        "Category",
        backref="products"
    )


# =========================================
# CART MODEL
# =========================================

class Cart(db.Model):

    __tablename__ = "cart"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False,
        unique=True
    )


# =========================================
# CART ITEM MODEL
# =========================================

class CartItem(db.Model):

    __tablename__ = "cart_items"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    cart_id = db.Column(
        db.Integer,
        db.ForeignKey("cart.id"),
        nullable=False
    )

    product_id = db.Column(
        db.Integer,
        db.ForeignKey("products.id"),
        nullable=False
    )

    quantity = db.Column(
        db.Integer,
        default=1
    )

    product = db.relationship(
        "Product"
    )

    cart = db.relationship(
        "Cart",
        backref="items"
    )


# =========================================
# ORDER MODEL
# =========================================

class Order(db.Model):

    __tablename__ = "orders"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    total_amount = db.Column(
        db.Numeric(10, 2),
        nullable=False
    )

    status = db.Column(
        db.String(50),
        default="Placed"
    )

    shipping_address = db.Column(
        db.Text,
        nullable=False
    )

    created_at = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )


# =========================================
# ORDER ITEM MODEL
# =========================================

class OrderItem(db.Model):

    __tablename__ = "order_items"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    order_id = db.Column(
        db.Integer,
        db.ForeignKey("orders.id"),
        nullable=False
    )

    product_id = db.Column(
        db.Integer,
        db.ForeignKey("products.id"),
        nullable=False
    )

    quantity = db.Column(
        db.Integer,
        nullable=False
    )

    price = db.Column(
        db.Numeric(10, 2),
        nullable=False
    )

    product = db.relationship(
        "Product"
    )


# =========================================
# LOGIN MANAGER
# =========================================

@login_manager.user_loader
def load_user(user_id):

    return db.session.get(
        User,
        int(user_id)
    )


# =========================================
# HOME
# =========================================

@app.route("/")
def index():

    products = Product.query.order_by(
        Product.id.desc()
    ).limit(8).all()

    categories = Category.query.all()

    return render_template(
        "index.html",
        products=products,
        categories=categories
    )


# =========================================
# PRODUCTS
# =========================================

@app.route("/products")
def products():

    search = request.args.get(
        "search",
        ""
    )

    category_id = request.args.get(
        "category",
        type=int
    )

    query = Product.query

    if search:

        query = query.filter(
            Product.name.ilike(
                f"%{search}%"
            )
        )

    if category_id:

        query = query.filter(
            Product.category_id == category_id
        )

    products = query.all()

    categories = Category.query.all()

    return render_template(
        "products.html",
        products=products,
        categories=categories,
        search=search
    )


# =========================================
# PRODUCT DETAILS
# =========================================

@app.route("/product/<int:product_id>")
def product_details(product_id):

    product = Product.query.get_or_404(
        product_id
    )

    return render_template(
        "product_details.html",
        product=product
    )

# =========================================
# BUY NOW
# =========================================

@app.route("/buy-now/<int:product_id>")
@login_required
def buy_now(product_id):

    product = Product.query.get_or_404(
        product_id
    )

    # -----------------------------------------
    # Check stock
    # -----------------------------------------

    if product.stock <= 0:

        flash(
            "This product is currently out of stock.",
            "danger"
        )

        return redirect(
            url_for(
                "product_details",
                product_id=product.id
            )
        )

    # -----------------------------------------
    # Store Buy Now product in session
    # -----------------------------------------

    session["buy_now_product_id"] = product.id

    session["buy_now_quantity"] = 1

    # -----------------------------------------
    # Go directly to checkout
    # -----------------------------------------

    return redirect(
        url_for("buy_now_checkout")
    )
# =========================================
# BUY NOW CHECKOUT
# =========================================

@app.route(
    "/buy-now-checkout",
    methods=["GET", "POST"]
)
@login_required
def buy_now_checkout():

    # -----------------------------------------
    # Get product from session
    # -----------------------------------------

    product_id = session.get(
        "buy_now_product_id"
    )

    quantity = session.get(
        "buy_now_quantity",
        1
    )

    # -----------------------------------------
    # Check session
    # -----------------------------------------

    if not product_id:

        flash(
            "Please select a product first.",
            "warning"
        )

        return redirect(
            url_for("index")
        )

    # -----------------------------------------
    # Get product
    # -----------------------------------------

    product = Product.query.get_or_404(
        product_id
    )

    # -----------------------------------------
    # Check stock
    # -----------------------------------------

    if product.stock < quantity:

        flash(
            "Not enough stock available.",
            "danger"
        )

        return redirect(
            url_for(
                "product_details",
                product_id=product.id
            )
        )

    # -----------------------------------------
    # Calculate total
    # -----------------------------------------

    total = float(
        product.price
    ) * quantity

    # -----------------------------------------
    # POST - Place Order
    # -----------------------------------------

    if request.method == "POST":

        address = request.form.get(
            "address"
        )

        # -------------------------------------
        # Validate address
        # -------------------------------------

        if not address:

            flash(
                "Please enter your shipping address.",
                "danger"
            )

            return redirect(
                url_for("buy_now_checkout")
            )

        # -------------------------------------
        # Create Order
        # -------------------------------------

        order = Order(

            user_id=current_user.id,

            total_amount=total,

            status="Placed",

            shipping_address=address

        )

        db.session.add(order)

        db.session.commit()

        # -------------------------------------
        # Create Order Item
        # -------------------------------------

        order_item = OrderItem(

            order_id=order.id,

            product_id=product.id,

            quantity=quantity,

            price=product.price

        )

        db.session.add(order_item)

        # -------------------------------------
        # Reduce Stock
        # -------------------------------------

        product.stock -= quantity

        db.session.commit()

        # -------------------------------------
        # Clear Buy Now session
        # -------------------------------------

        session.pop(
            "buy_now_product_id",
            None
        )

        session.pop(
            "buy_now_quantity",
            None
        )

        # -------------------------------------
        # Success
        # -------------------------------------

        flash(
            "Order placed successfully!",
            "success"
        )

        return redirect(
            url_for("orders")
        )

    # -----------------------------------------
    # Show Checkout Page
    # -----------------------------------------

    return render_template(
        "checkout.html",
        items=[],
        total=total,
        buy_now_product=product,
        buy_now_quantity=quantity
    )


# =========================================
# INSERT PRODUCT
# =========================================

@app.route(
    "/insert-product",
    methods=["GET", "POST"]
)
def insert_product():

    # -----------------------------------------
    # GET REQUEST
    # Show product form
    # -----------------------------------------

    if request.method == "GET":

        categories = Category.query.all()

        return render_template(
            "insert_product.html",
            categories=categories
        )

    # -----------------------------------------
    # POST REQUEST
    # Save product into database
    # -----------------------------------------

    name = request.form.get("name")

    description = request.form.get("description")

    price = request.form.get("price")

    rating = request.form.get("rating")

    stock = request.form.get("stock")

    category_id = request.form.get("category_id")

    image = request.form.get("image")


    # -----------------------------------------
    # VALIDATION
    # -----------------------------------------

    if not name:

        flash(
            "Please enter product name.",
            "danger"
        )

        return redirect(
            url_for("insert_product")
        )


    if not price:

        flash(
            "Please enter product price.",
            "danger"
        )

        return redirect(
            url_for("insert_product")
        )


    if not category_id:

        flash(
            "Please select a category.",
            "danger"
        )

        return redirect(
            url_for("insert_product")
        )


    # -----------------------------------------
    # Convert values
    # -----------------------------------------

    try:

        price = float(price)

        rating = float(
            rating
        ) if rating else 0.0

        stock = int(
            stock
        ) if stock else 0

        category_id = int(
            category_id
        )

    except ValueError:

        flash(
            "Please enter valid numeric values.",
            "danger"
        )

        return redirect(
            url_for("insert_product")
        )


    # -----------------------------------------
    # Create Product
    # -----------------------------------------

    product = Product(

        name=name,

        description=description,

        price=price,

        image=image,

        category_id=category_id,

        stock=stock,

        rating=rating

    )


    # -----------------------------------------
    # Save to MySQL
    # -----------------------------------------

    db.session.add(product)

    db.session.commit()


    # -----------------------------------------
    # Success message
    # -----------------------------------------

    flash(
        "Product added successfully!",
        "success"
    )


    # -----------------------------------------
    # Go to Home Page
    # -----------------------------------------

    return redirect(
        url_for("index")
    )


# =========================================
# REGISTER
# =========================================

@app.route(
    "/register",
    methods=["GET", "POST"]
)
def register():

    if request.method == "POST":

        name = request.form.get(
            "name"
        )

        email = request.form.get(
            "email"
        )

        password = request.form.get(
            "password"
        )

        existing_user = User.query.filter_by(
            email=email
        ).first()

        if existing_user:

            flash(
                "Email already registered.",
                "danger"
            )

            return redirect(
                url_for("register")
            )

        hashed_password = generate_password_hash(
            password
        )

        user = User(
            name=name,
            email=email,
            password=hashed_password
        )

        db.session.add(user)

        db.session.commit()

        flash(
            "Registration successful. Please login.",
            "success"
        )

        return redirect(
            url_for("login")
        )

    return render_template(
        "register.html"
    )


# =========================================
# LOGIN
# =========================================

@app.route(
    "/login",
    methods=["GET", "POST"]
)
def login():

    if request.method == "POST":

        email = request.form.get(
            "email"
        )

        password = request.form.get(
            "password"
        )

        user = User.query.filter_by(
            email=email
        ).first()

        if user and check_password_hash(
            user.password,
            password
        ):

            login_user(user)

            flash(
                "Login successful!",
                "success"
            )

            return redirect(
                url_for("index")
            )

        flash(
            "Invalid email or password.",
            "danger"
        )

    return render_template(
        "login.html"
    )


# =========================================
# LOGOUT
# =========================================

@app.route("/logout")
@login_required
def logout():

    logout_user()

    flash(
        "You have been logged out.",
        "success"
    )

    return redirect(
        url_for("index")
    )


# =========================================
# ADD TO CART
# =========================================

@app.route(
    "/add-to-cart/<int:product_id>"
)
@login_required
def add_to_cart(product_id):

    product = Product.query.get_or_404(
        product_id
    )

    cart = Cart.query.filter_by(
        user_id=current_user.id
    ).first()

    if not cart:

        cart = Cart(
            user_id=current_user.id
        )

        db.session.add(cart)

        db.session.commit()

    item = CartItem.query.filter_by(
        cart_id=cart.id,
        product_id=product.id
    ).first()

    if item:

        item.quantity += 1

    else:

        item = CartItem(
            cart_id=cart.id,
            product_id=product.id,
            quantity=1
        )

        db.session.add(item)

    db.session.commit()

    flash(
        f"{product.name} added to cart.",
        "success"
    )

    return redirect(
        request.referrer or url_for("index")
    )


# =========================================
# CART
# =========================================

@app.route("/cart")
@login_required
def cart():

    cart = Cart.query.filter_by(
        user_id=current_user.id
    ).first()

    items = []

    total = 0

    if cart:

        items = CartItem.query.filter_by(
            cart_id=cart.id
        ).all()

        for item in items:

            total += float(
                item.product.price
            ) * item.quantity

    return render_template(
        "cart.html",
        items=items,
        total=total
    )


# =========================================
# REMOVE FROM CART
# =========================================

@app.route(
    "/remove-from-cart/<int:item_id>"
)
@login_required
def remove_from_cart(item_id):

    item = CartItem.query.get_or_404(
        item_id
    )

    cart = Cart.query.filter_by(
        user_id=current_user.id
    ).first()

    if cart and item.cart_id == cart.id:

        db.session.delete(item)

        db.session.commit()

        flash(
            "Product removed from cart.",
            "success"
        )

    return redirect(
        url_for("cart")
    )


# =========================================
# CHECKOUT
# =========================================

@app.route(
    "/checkout",
    methods=["GET", "POST"]
)
@login_required
def checkout():

    cart = Cart.query.filter_by(
        user_id=current_user.id
    ).first()

    if not cart:

        flash(
            "Your cart is empty.",
            "warning"
        )

        return redirect(
            url_for("cart")
        )

    items = CartItem.query.filter_by(
        cart_id=cart.id
    ).all()

    if not items:

        flash(
            "Your cart is empty.",
            "warning"
        )

        return redirect(
            url_for("cart")
        )

    total = 0

    for item in items:

        total += float(
            item.product.price
        ) * item.quantity

    if request.method == "POST":

        address = request.form.get(
            "address"
        )

        if not address:

            flash(
                "Please enter your shipping address.",
                "danger"
            )

            return redirect(
                url_for("checkout")
            )

        order = Order(
            user_id=current_user.id,
            total_amount=total,
            status="Placed",
            shipping_address=address
        )

        db.session.add(order)

        db.session.commit()

        for item in items:

            order_item = OrderItem(
                order_id=order.id,
                product_id=item.product_id,
                quantity=item.quantity,
                price=item.product.price
            )

            db.session.add(order_item)

        for item in items:

            db.session.delete(item)

        db.session.commit()

        flash(
            "Order placed successfully!",
            "success"
        )

        return redirect(
            url_for("orders")
        )

    return render_template(
        "checkout.html",
        items=items,
        total=total
    )


# =========================================
# ORDERS
# =========================================

@app.route("/orders")
@login_required
def orders():

    orders = Order.query.filter_by(
        user_id=current_user.id
    ).order_by(
        Order.id.desc()
    ).all()

    return render_template(
        "orders.html",
        orders=orders
    )


# =========================================
# AI CHATBOT PAGE
# =========================================


# =========================================
# AI CHATBOT API
# =========================================

@app.route(
    "/chatbot",
    methods=["POST"]
)
def chatbot():

    data = request.get_json(
        silent=True
    ) or {}

    user_message = data.get(
        "message",
        ""
    ).strip()


    # -----------------------------------------
    # Check empty message
    # -----------------------------------------

    if not user_message:

        return jsonify({
            "reply": "Please enter a message."
        }), 400


    # -----------------------------------------
    # Send message to Gemini
    # -----------------------------------------

    try:

        response = client.interactions.create(
            model="gemini-3.6-flash",
            input=user_message
        )


        return jsonify({
            "reply": response.output_text
        })


    except Exception as e:

        print(
            "Gemini Error:",
            e
        )


        return jsonify({
            "reply": (
                "Sorry, I am unable to respond "
                "right now. Please try again."
            )
        }), 500


# =========================================
# DATABASE INITIALIZATION
# =========================================

with app.app_context():

    db.create_all()


# =========================================
# RUN APPLICATION
# =========================================

if __name__ == "__main__":

    app.run(
        debug=True
    )