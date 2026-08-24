import sys
import os
from decimal import Decimal

# Add current path to python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from database import SessionLocal, engine, Base
from models.product import Category, Product, ProductImage
from models.user import Role

def seed_database():
    print("Connecting to database...")
    db = SessionLocal()
    try:
        # Create tables if not exist
        Base.metadata.create_all(bind=engine)
        
        # Seed default roles if not exists
        for role_name in ["ROLE_CUSTOMER", "ROLE_ADMIN"]:
            if not db.query(Role).filter(Role.name == role_name).first():
                role = Role(name=role_name)
                db.add(role)
        db.commit()

        # Clear existing catalog data
        print("Clearing existing catalog data...")
        db.query(ProductImage).delete()
        db.query(Product).delete()
        db.query(Category).delete()
        db.commit()

        print("Seeding categories and products...")
        
        # 1. Electronics
        electronics = Category(
            name="Electronics",
            description="High-tech gadgets, smartphones, laptops, audio gear, and wearables."
        )
        db.add(electronics)
        db.commit()
        db.refresh(electronics)

        elec_products = [
            {
                "name": "MacBook Pro 16\" (M3 Max)",
                "description": "Apple MacBook Pro 16-inch with M3 Max chip, 36GB Unified Memory, 1TB SSD storage. Liquid Retina XDR display, Space Black finish.",
                "price": Decimal("299900.00"),
                "stock": 15,
                "image": "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=800&auto=format&fit=crop&q=80"
            },
            {
                "name": "iPhone 15 Pro (128GB)",
                "description": "Apple iPhone 15 Pro in Natural Titanium. Features a strong and light titanium design, A17 Pro chip, customizable Action button, and advanced 48MP camera system.",
                "price": Decimal("129900.00"),
                "stock": 30,
                "image": "https://images.unsplash.com/photo-1510557880182-3d4d3cba35a5?w=800&auto=format&fit=crop&q=80"
            },
            {
                "name": "Sony WH-1000XM5 Headphones",
                "description": "Sony WH-1000XM5 Wireless Industry Leading Noise Canceling Headphones. Features 30 hours of battery life, hands-free calling, and optimized sound controls.",
                "price": Decimal("29990.00"),
                "stock": 25,
                "image": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=800&auto=format&fit=crop&q=80"
            },
            {
                "name": "Apple Watch Series 9 GPS 45mm",
                "description": "Apple Watch Series 9 with Midnight Aluminum Case and Midnight Sport Band. Advanced health features, bright Always-On Retina display, and double-tap gesture control.",
                "price": Decimal("41900.00"),
                "stock": 20,
                "image": "https://images.unsplash.com/photo-1508685096489-7aacd43bd3b1?w=800&auto=format&fit=crop&q=80"
            }
        ]
        
        for p_info in elec_products:
            p = Product(
                name=p_info["name"],
                description=p_info["description"],
                price=p_info["price"],
                stock=p_info["stock"],
                category_id=electronics.id
            )
            p.images.append(ProductImage(image_url=p_info["image"], is_primary=True))
            db.add(p)

        # 2. Fashion & Apparel
        fashion = Category(
            name="Fashion & Apparel",
            description="Premium designer clothing, sneakers, backpacks, and accessories."
        )
        db.add(fashion)
        db.commit()
        db.refresh(fashion)

        fashion_products = [
            {
                "name": "Levi's Men's 511 Slim Jeans",
                "description": "Levi's Men's 511 Slim Fit Jeans made with premium denim and modern stretch technology for comfort.",
                "price": Decimal("2999.00"),
                "stock": 50,
                "image": "https://images.unsplash.com/photo-1542272604-787c3835535d?w=800&auto=format&fit=crop&q=80"
            },
            {
                "name": "Nike Air Max 270 Sneakers",
                "description": "Nike Air Max 270 Men's Running Shoes. Featuring Nike's biggest heel Air unit yet, delivering a super-soft ride that feels as revolutionary as it looks.",
                "price": Decimal("12995.00"),
                "stock": 40,
                "image": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=800&auto=format&fit=crop&q=80"
            },
            {
                "name": "Patagonia Torrentshell Jacket",
                "description": "Patagonia Torrentshell 3L Rain Jacket. Simple and unpretentious, it provides 3-layer H2No Performance Standard waterproof/breathable comfort.",
                "price": Decimal("9999.00"),
                "stock": 18,
                "image": "https://images.unsplash.com/photo-1551028719-00167b16eac5?w=800&auto=format&fit=crop&q=80"
            },
            {
                "name": "Herschel Heritage Backpack",
                "description": "Herschel Heritage Backpack in Classic Navy. Signature striped fabric liner, 15-inch laptop sleeve, and front pocket with key clip.",
                "price": Decimal("4999.00"),
                "stock": 35,
                "image": "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=800&auto=format&fit=crop&q=80"
            }
        ]

        for p_info in fashion_products:
            p = Product(
                name=p_info["name"],
                description=p_info["description"],
                price=p_info["price"],
                stock=p_info["stock"],
                category_id=fashion.id
            )
            p.images.append(ProductImage(image_url=p_info["image"], is_primary=True))
            db.add(p)

        # 3. Home & Kitchen
        kitchen = Category(
            name="Home & Kitchen",
            description="Essential kitchen appliances, blenders, coffee makers, and smart home vacuums."
        )
        db.add(kitchen)
        db.commit()
        db.refresh(kitchen)

        kitchen_products = [
            {
                "name": "Keurig K-Classic Coffee Maker",
                "description": "Keurig K-Classic Single Serve K-Cup Pod Coffee Brewer. Brews multiple K-Cup pod sizes (6, 8, 10 oz.) to ensure your perfect cup.",
                "price": Decimal("6999.00"),
                "stock": 22,
                "image": "https://images.unsplash.com/photo-1517256064527-09c53b2d0bc6?w=800&auto=format&fit=crop&q=80"
            },
            {
                "name": "Ninja Professional Blender",
                "description": "Ninja Professional Blender 1000 with 1000 watts of professional power and Total Crushing Technology to crush ice and frozen fruit in seconds.",
                "price": Decimal("9999.00"),
                "stock": 15,
                "image": "https://images.unsplash.com/photo-1578643463396-0997cb5328c1?w=800&auto=format&fit=crop&q=80"
            },
            {
                "name": "Instant Pot Duo Plus 9-in-1",
                "description": "Instant Pot Duo Plus 9-in-1 Electric Pressure Cooker, Slow Cooker, Rice Cooker, Steamer, Sauté, Yogurt Maker, Warm, and Sterilizer. 6 Quart capacity.",
                "price": Decimal("11990.00"),
                "stock": 25,
                "image": "https://images.unsplash.com/photo-1584269600464-37b1b58a9fe7?w=800&auto=format&fit=crop&q=80"
            },
            {
                "name": "Dyson V8 Cordless Vacuum Cleaner",
                "description": "Dyson V8 Absolute Cord-Free Vacuum. Engineered for whole-home cleaning. Up to 40 minutes of run time, advanced whole-machine filtration.",
                "price": Decimal("39900.00"),
                "stock": 10,
                "image": "https://images.unsplash.com/photo-1558317374-067fb5f30001?w=800&auto=format&fit=crop&q=80"
            }
        ]

        for p_info in kitchen_products:
            p = Product(
                name=p_info["name"],
                description=p_info["description"],
                price=p_info["price"],
                stock=p_info["stock"],
                category_id=kitchen.id
            )
            p.images.append(ProductImage(image_url=p_info["image"], is_primary=True))
            db.add(p)

        # 4. Fitness & Outdoors
        fitness = Category(
            name="Fitness & Outdoors",
            description="Exercise equipment, dumbbells, GPS cyclocomputers, and insulated flasks."
        )
        db.add(fitness)
        db.commit()
        db.refresh(fitness)

        fitness_products = [
            {
                "name": "Garmin Edge 530 GPS Cycling",
                "description": "Garmin Edge 530 Performance GPS Cycling Computer with mapping, dynamic performance monitoring, and safety insights.",
                "price": Decimal("24999.00"),
                "stock": 12,
                "image": "https://images.unsplash.com/photo-1485965120184-e220f721d03e?w=800&auto=format&fit=crop&q=80"
            },
            {
                "name": "Hydro Flask Wide Mouth Bottle",
                "description": "Hydro Flask 32 oz Wide Mouth Water Bottle with Flex Cap. TempShield double-wall vacuum insulation keeps drinks cold up to 24 hours or hot up to 12.",
                "price": Decimal("2499.00"),
                "stock": 50,
                "image": "https://images.unsplash.com/photo-1602143407151-7111542de6e8?w=800&auto=format&fit=crop&q=80"
            },
            {
                "name": "Bowflex Adjustable Dumbbells",
                "description": "Bowflex SelectTech 552 Adjustable Dumbbells. Replaces up to 15 pairs of dumbbells. Adjusts from 5 lbs up to 52.5 lbs in 2.5 lb increments.",
                "price": Decimal("34900.00"),
                "stock": 8,
                "image": "https://images.unsplash.com/photo-1638536532686-d610adfc8e5c?w=800&auto=format&fit=crop&q=80"
            }
        ]

        for p_info in fitness_products:
            p = Product(
                name=p_info["name"],
                description=p_info["description"],
                price=p_info["price"],
                stock=p_info["stock"],
                category_id=fitness.id
            )
            p.images.append(ProductImage(image_url=p_info["image"], is_primary=True))
            db.add(p)

        db.commit()
        print("Database seeded successfully with premium catalog items!")

    except Exception as e:
        db.rollback()
        print(f"Error seeding database: {e}")
        raise e
    finally:
        db.close()

if __name__ == "__main__":
    seed_database()
