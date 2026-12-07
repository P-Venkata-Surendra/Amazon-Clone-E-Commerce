from app import app, db, Category, Product


# =========================================
# CATEGORIES
# =========================================

categories = [
    "Mobiles",
    "Laptops",
    "Electronics",
    "Fashion",
    "Shoes",
    "Home & Kitchen",
    "Books",
    "Watches",
    "Gaming",
    "Beauty",
    "Grocery"
]


# =========================================
# PRODUCTS
# =========================================

products = [

    # =====================================
    # MOBILES
    # =====================================

    {
        "name": "Samsung Galaxy S25",
        "description": "Latest Samsung Galaxy smartphone with powerful performance and advanced camera features.",
        "price": 74999.00,
        "image": "samsung_s25.jpg",
        "category": "Mobiles",
        "stock": 50,
        "rating": 4.5
    },

    {
        "name": "Apple iPhone 16",
        "description": "Apple iPhone with advanced performance, excellent camera and premium design.",
        "price": 79999.00,
        "image": "iphone_16.jpg",
        "category": "Mobiles",
        "stock": 40,
        "rating": 4.7
    },

    {
        "name": "OnePlus 13",
        "description": "High-performance OnePlus smartphone with fast processor and premium display.",
        "price": 69999.00,
        "image": "oneplus_13.jpg",
        "category": "Mobiles",
        "stock": 35,
        "rating": 4.4
    },

    {
        "name": "Google Pixel 9",
        "description": "Google Pixel smartphone with advanced AI features and excellent camera quality.",
        "price": 79999.00,
        "image": "google_pixel_9.jpg",
        "category": "Mobiles",
        "stock": 30,
        "rating": 4.6
    },

    {
        "name": "Redmi Note 14 Pro",
        "description": "Feature-rich Redmi smartphone with high-resolution display and powerful battery.",
        "price": 29999.00,
        "image": "redmi_note_14.jpg",
        "category": "Mobiles",
        "stock": 70,
        "rating": 4.3
    },


    # =====================================
    # LAPTOPS
    # =====================================

    {
        "name": "HP Pavilion 15",
        "description": "Powerful HP laptop suitable for students, professionals and everyday computing.",
        "price": 65999.00,
        "image": "hp_pavilion_15.jpg",
        "category": "Laptops",
        "stock": 25,
        "rating": 4.4
    },

    {
        "name": "Dell Inspiron 15",
        "description": "Reliable Dell laptop with excellent performance for work and study.",
        "price": 62999.00,
        "image": "dell_inspiron_15.jpg",
        "category": "Laptops",
        "stock": 30,
        "rating": 4.3
    },

    {
        "name": "Lenovo IdeaPad Slim 5",
        "description": "Slim and lightweight Lenovo laptop designed for productivity and entertainment.",
        "price": 57999.00,
        "image": "lenovo_ideapad_slim5.jpg",
        "category": "Laptops",
        "stock": 20,
        "rating": 4.5
    },

    {
        "name": "ASUS Vivobook 15",
        "description": "Modern ASUS laptop with stylish design and strong everyday performance.",
        "price": 54999.00,
        "image": "asus_vivobook_15.jpg",
        "category": "Laptops",
        "stock": 25,
        "rating": 4.4
    },

    {
        "name": "Acer Aspire 5",
        "description": "Affordable Acer laptop suitable for office work, study and entertainment.",
        "price": 48999.00,
        "image": "acer_aspire_5.jpg",
        "category": "Laptops",
        "stock": 35,
        "rating": 4.2
    },


    # =====================================
    # ELECTRONICS
    # =====================================

    {
        "name": "Sony Wireless Headphones",
        "description": "Premium wireless headphones with immersive sound and comfortable ear cushions.",
        "price": 8999.00,
        "image": "sony_headphones.jpg",
        "category": "Electronics",
        "stock": 100,
        "rating": 4.5
    },

    {
        "name": "boAt Airdopes 141",
        "description": "Wireless Bluetooth earbuds with long battery life and powerful audio.",
        "price": 1299.00,
        "image": "boat_airdopes_141.jpg",
        "category": "Electronics",
        "stock": 150,
        "rating": 4.2
    },

    {
        "name": "JBL Bluetooth Speaker",
        "description": "Portable Bluetooth speaker with powerful audio and long battery life.",
        "price": 3999.00,
        "image": "jbl_speaker.jpg",
        "category": "Electronics",
        "stock": 80,
        "rating": 4.5
    },

    {
        "name": "Samsung 55 Inch Smart TV",
        "description": "4K smart television with vibrant picture quality and smart entertainment features.",
        "price": 54999.00,
        "image": "samsung_55_tv.jpg",
        "category": "Electronics",
        "stock": 15,
        "rating": 4.6
    },

    {
        "name": "Amazon Echo Dot",
        "description": "Smart speaker with voice assistant, music streaming and smart home control.",
        "price": 4499.00,
        "image": "echo_dot.jpg",
        "category": "Electronics",
        "stock": 60,
        "rating": 4.4
    },


    # =====================================
    # FASHION
    # =====================================

    {
        "name": "Men's Cotton Casual Shirt",
        "description": "Comfortable cotton casual shirt suitable for everyday wear.",
        "price": 999.00,
        "image": "mens_cotton_shirt.jpg",
        "category": "Fashion",
        "stock": 100,
        "rating": 4.2
    },

    {
        "name": "Men's Regular Fit Jeans",
        "description": "Classic regular-fit jeans made from comfortable denim fabric.",
        "price": 1499.00,
        "image": "mens_jeans.jpg",
        "category": "Fashion",
        "stock": 80,
        "rating": 4.3
    },

    {
        "name": "Women's Casual Kurti",
        "description": "Stylish women's kurti suitable for casual and everyday occasions.",
        "price": 899.00,
        "image": "womens_kurti.jpg",
        "category": "Fashion",
        "stock": 90,
        "rating": 4.4
    },

    {
        "name": "Women's Designer Dress",
        "description": "Elegant women's dress with a modern and comfortable design.",
        "price": 1999.00,
        "image": "womens_dress.jpg",
        "category": "Fashion",
        "stock": 50,
        "rating": 4.5
    },

    {
        "name": "Men's Premium T-Shirt",
        "description": "Premium cotton T-shirt with a comfortable fit and modern style.",
        "price": 699.00,
        "image": "mens_tshirt.jpg",
        "category": "Fashion",
        "stock": 120,
        "rating": 4.3
    },


    # =====================================
    # SHOES
    # =====================================

    {
        "name": "Nike Men's Running Shoes",
        "description": "Comfortable running shoes designed for everyday fitness and running.",
        "price": 4999.00,
        "image": "nike_running_shoes.jpg",
        "category": "Shoes",
        "stock": 60,
        "rating": 4.6
    },

    {
        "name": "Adidas Sports Shoes",
        "description": "Lightweight sports shoes suitable for running, walking and workouts.",
        "price": 3999.00,
        "image": "adidas_sports_shoes.jpg",
        "category": "Shoes",
        "stock": 70,
        "rating": 4.5
    },

    {
        "name": "Puma Casual Sneakers",
        "description": "Stylish casual sneakers designed for everyday comfort.",
        "price": 2999.00,
        "image": "puma_sneakers.jpg",
        "category": "Shoes",
        "stock": 55,
        "rating": 4.4
    },

    {
        "name": "Men's Formal Shoes",
        "description": "Classic formal shoes suitable for office and professional occasions.",
        "price": 2499.00,
        "image": "mens_formal_shoes.jpg",
        "category": "Shoes",
        "stock": 45,
        "rating": 4.2
    },


    # =====================================
    # HOME & KITCHEN
    # =====================================

    {
        "name": "Prestige Electric Cooker",
        "description": "Convenient electric cooker designed for fast and easy cooking.",
        "price": 2499.00,
        "image": "prestige_cooker.jpg",
        "category": "Home & Kitchen",
        "stock": 40,
        "rating": 4.3
    },

    {
        "name": "Philips Mixer Grinder",
        "description": "Powerful mixer grinder suitable for grinding, blending and kitchen preparation.",
        "price": 3499.00,
        "image": "philips_mixer.jpg",
        "category": "Home & Kitchen",
        "stock": 50,
        "rating": 4.5
    },

    {
        "name": "Milton Water Bottle",
        "description": "Durable water bottle suitable for home, office, school and travel.",
        "price": 599.00,
        "image": "milton_bottle.jpg",
        "category": "Home & Kitchen",
        "stock": 100,
        "rating": 4.4
    },

    {
        "name": "Non Stick Cookware Set",
        "description": "Complete non-stick cookware set for convenient everyday cooking.",
        "price": 2999.00,
        "image": "cookware_set.jpg",
        "category": "Home & Kitchen",
        "stock": 35,
        "rating": 4.3
    },


    # =====================================
    # BOOKS
    # =====================================

    {
        "name": "Python Programming Guide",
        "description": "Beginner-friendly guide to Python programming and software development.",
        "price": 599.00,
        "image": "python_book.jpg",
        "category": "Books",
        "stock": 100,
        "rating": 4.6
    },

    {
        "name": "Java Programming Complete Guide",
        "description": "Comprehensive Java programming book for beginners and developers.",
        "price": 699.00,
        "image": "java_book.jpg",
        "category": "Books",
        "stock": 80,
        "rating": 4.7
    },

    {
        "name": "SQL Database Fundamentals",
        "description": "Learn SQL, relational databases and database management concepts.",
        "price": 499.00,
        "image": "sql_book.jpg",
        "category": "Books",
        "stock": 75,
        "rating": 4.5
    },

    {
        "name": "Web Development Essentials",
        "description": "Learn HTML, CSS, JavaScript and modern web development fundamentals.",
        "price": 649.00,
        "image": "web_development_book.jpg",
        "category": "Books",
        "stock": 70,
        "rating": 4.4
    },


    # =====================================
    # WATCHES
    # =====================================

    {
        "name": "Titan Analog Watch",
        "description": "Elegant Titan analog watch with a classic design.",
        "price": 2999.00,
        "image": "titan_watch.jpg",
        "category": "Watches",
        "stock": 50,
        "rating": 4.5
    },

    {
        "name": "Casio Digital Watch",
        "description": "Durable Casio digital watch with a practical everyday design.",
        "price": 1999.00,
        "image": "casio_watch.jpg",
        "category": "Watches",
        "stock": 65,
        "rating": 4.4
    },

    {
        "name": "Noise Smart Watch",
        "description": "Smart watch with fitness tracking, notifications and modern features.",
        "price": 2499.00,
        "image": "noise_smartwatch.jpg",
        "category": "Watches",
        "stock": 80,
        "rating": 4.3
    },


    # =====================================
    # GAMING
    # =====================================

    {
        "name": "Sony PlayStation 5",
        "description": "Next-generation gaming console with powerful performance and immersive gaming.",
        "price": 54999.00,
        "image": "playstation_5.jpg",
        "category": "Gaming",
        "stock": 10,
        "rating": 4.8
    },

    {
        "name": "Xbox Wireless Controller",
        "description": "Wireless gaming controller designed for comfortable and responsive gameplay.",
        "price": 5499.00,
        "image": "xbox_controller.jpg",
        "category": "Gaming",
        "stock": 30,
        "rating": 4.6
    },

    {
        "name": "Logitech Gaming Mouse",
        "description": "High-performance gaming mouse with accurate tracking and ergonomic design.",
        "price": 2999.00,
        "image": "logitech_gaming_mouse.jpg",
        "category": "Gaming",
        "stock": 60,
        "rating": 4.5
    },


    # =====================================
    # BEAUTY
    # =====================================

    {
        "name": "Lakme Face Cream",
        "description": "Daily skincare cream designed for smooth and moisturized skin.",
        "price": 499.00,
        "image": "lakme_face_cream.jpg",
        "category": "Beauty",
        "stock": 100,
        "rating": 4.2
    },

    {
        "name": "Maybelline Lipstick",
        "description": "Long-lasting lipstick with a smooth finish and comfortable application.",
        "price": 699.00,
        "image": "maybelline_lipstick.jpg",
        "category": "Beauty",
        "stock": 80,
        "rating": 4.4
    },

    {
        "name": "Himalaya Face Wash",
        "description": "Gentle daily face wash designed to cleanse the skin.",
        "price": 249.00,
        "image": "himalaya_facewash.jpg",
        "category": "Beauty",
        "stock": 120,
        "rating": 4.3
    },


    # =====================================
    # GROCERY
    # =====================================

    {
        "name": "India Gate Basmati Rice",
        "description": "Premium quality basmati rice suitable for everyday cooking.",
        "price": 999.00,
        "image": "india_gate_rice.jpg",
        "category": "Grocery",
        "stock": 100,
        "rating": 4.5
    },

    {
        "name": "Tata Tea Premium",
        "description": "Premium tea blend suitable for refreshing everyday tea.",
        "price": 499.00,
        "image": "tata_tea.jpg",
        "category": "Grocery",
        "stock": 150,
        "rating": 4.4
    },

    {
        "name": "Aashirvaad Atta",
        "description": "Whole wheat flour suitable for preparing soft and tasty rotis.",
        "price": 499.00,
        "image": "aashirvaad_atta.jpg",
        "category": "Grocery",
        "stock": 120,
        "rating": 4.5
    },

    {
        "name": "Fortune Sunflower Oil",
        "description": "Refined sunflower cooking oil suitable for everyday cooking.",
        "price": 799.00,
        "image": "fortune_oil.jpg",
        "category": "Grocery",
        "stock": 100,
        "rating": 4.3
    }

]


# =========================================
# INSERT DATA
# =========================================

def insert_products():

    with app.app_context():

        print("\n=========================================")
        print("AMAZON CLONE - PRODUCT INSERTION")
        print("=========================================\n")

        # -------------------------------------
        # Create tables if they don't exist
        # -------------------------------------

        db.create_all()

        # -------------------------------------
        # Insert categories
        # -------------------------------------

        print("Checking categories...\n")

        category_objects = {}

        for category_name in categories:

            category = Category.query.filter_by(
                name=category_name
            ).first()

            if category is None:

                category = Category(
                    name=category_name
                )

                db.session.add(category)
                db.session.flush()

                print(
                    f"[ADDED CATEGORY] {category_name}"
                )

            else:

                print(
                    f"[EXISTS] {category_name}"
                )

            category_objects[category_name] = category

        db.session.commit()

        # -------------------------------------
        # Insert products
        # -------------------------------------

        print("\nChecking products...\n")

        added_count = 0
        skipped_count = 0

        for product_data in products:

            existing_product = Product.query.filter_by(
                name=product_data["name"]
            ).first()

            if existing_product:

                print(
                    f"[SKIPPED] {product_data['name']}"
                )

                skipped_count += 1

                continue

            category = category_objects[
                product_data["category"]
            ]

            product = Product(
                name=product_data["name"],
                description=product_data["description"],
                price=product_data["price"],
                image=product_data["image"],
                category_id=category.id,
                stock=product_data["stock"],
                rating=product_data["rating"]
            )

            db.session.add(product)

            added_count += 1

            print(
                f"[ADDED PRODUCT] "
                f"{product_data['name']}"
            )

        # -------------------------------------
        # Save products
        # -------------------------------------

        db.session.commit()

        # -------------------------------------
        # Final result
        # -------------------------------------

        print("\n=========================================")
        print("INSERTION COMPLETED")
        print("=========================================")

        print(
            f"Products Added   : {added_count}"
        )

        print(
            f"Products Skipped : {skipped_count}"
        )

        print(
            f"Total Products   : {Product.query.count()}"
        )

        print(
            f"Total Categories  : {Category.query.count()}"
        )

        print("=========================================\n")


# =========================================
# RUN SCRIPT
# =========================================

if __name__ == "__main__":

    insert_products()