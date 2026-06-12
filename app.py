import os
import base64
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication
from flask import Flask, render_template, jsonify, request, send_from_directory

app = Flask(__name__)

# Menu database based on image assets
MENU_DATA = {
    "Pizzas": [
        {
            "id": "p1",
            "name": "Deviled Chicken Pizza",
            "prices": {
                "Small": 1000,
                "Medium": 1900,
                "Large": 2700
            },
            "image_url": "https://www.facebook.com/p/Pizza-House-Vavuniya-100067309757061/"
        },
        {
            "id": "p2",
            "name": "Chilli Chicken Pizza",
            "prices": {
                "Small": 1100,
                "Medium": 2000,
                "Large": 2800
            },
            "image_url": "https://www.eatlanka.com/product/restaurant/jaffna-road-star-pizza-house/"
        },
        {
            "id": "p3",
            "name": "BBQ Chicken Pizza",
            "prices": {
                "Small": 1100,
                "Medium": 2000,
                "Large": 2800
            },
            "image_url": "https://loremflickr.com/400/300/pizza,food,bbq?lock=p3"
        },
        {
            "id": "p4",
            "name": "Tandoori Chicken Pizza",
            "prices": {
                "Small": 1200,
                "Medium": 2100,
                "Large": 2900
            },
            "image_url": "https://loremflickr.com/400/300/pizza,food,tandoori?lock=p4"
        },
        {
            "id": "p5",
            "name": "Chicken Pepparoni / Salamy",
            "prices": {
                "Small": 1200,
                "Medium": 2300,
                "Large": 3300
            },
            "image_url": "https://loremflickr.com/400/300/food,cooked,chicken?lock=p5"
        },
        {
            "id": "p6",
            "name": "Baby Pizza Chicken",
            "prices": {
                "Small": 950,
                "Medium": 1850,
                "Large": 2600
            },
            "image_url": "https://loremflickr.com/400/300/pizza,food,baby?lock=p6"
        },
        {
            "id": "p7",
            "name": "Mutton Pizza",
            "prices": {
                "Small": 1300,
                "Medium": 2500,
                "Large": 3300
            },
            "image_url": "https://loremflickr.com/400/300/pizza,food,mutton?lock=p7"
        },
        {
            "id": "p8",
            "name": "Beef Pizza",
            "prices": {
                "Small": 1200,
                "Medium": 2100,
                "Large": 2800
            },
            "image_url": "https://loremflickr.com/400/300/pizza,food,beef?lock=p8"
        },
        {
            "id": "p9",
            "name": "Beef Pepparoni / Salamy",
            "prices": {
                "Small": 1250,
                "Medium": 2350,
                "Large": 3400
            },
            "image_url": "https://loremflickr.com/400/300/food,cooked,beef?lock=p9"
        },
        {
            "id": "p10",
            "name": "Sea Food Pizza",
            "prices": {
                "Small": 1300,
                "Medium": 2200,
                "Large": 3000
            },
            "image_url": "https://loremflickr.com/400/300/pizza,food,sea?lock=p10"
        },
        {
            "id": "p11",
            "name": "Spicy Mixed Pizza",
            "prices": {
                "Small": 1350,
                "Medium": 2250,
                "Large": 3200
            },
            "image_url": "https://loremflickr.com/400/300/pizza,food,spicy?lock=p11"
        },
        {
            "id": "p12",
            "name": "Chicken Loves",
            "prices": {
                "Small": 1250,
                "Medium": 2100,
                "Large": 3100
            },
            "image_url": "https://loremflickr.com/400/300/food,cooked,chicken?lock=p12"
        },
        {
            "id": "p13",
            "name": "Special Pizza House Pizza",
            "prices": {
                "Small": 1350,
                "Medium": 2400,
                "Large": 3500
            },
            "image_url": "https://loremflickr.com/400/300/pizza,food?lock=p13"
        },
        {
            "id": "p14",
            "name": "Vegetable Pizza",
            "prices": {
                "Small": 900,
                "Medium": 1500,
                "Large": 2400
            },
            "image_url": "https://loremflickr.com/400/300/pizza,food,vegetable?lock=p14"
        },
        {
            "id": "p15",
            "name": "Mushroom Pizza",
            "prices": {
                "Small": 1000,
                "Medium": 1800,
                "Large": 2500
            },
            "image_url": "https://loremflickr.com/400/300/pizza,food,mushroom?lock=p15"
        },
        {
            "id": "p16",
            "name": "Pannier Pizza",
            "prices": {
                "Small": 1000,
                "Medium": 1800,
                "Large": 2500
            },
            "image_url": "https://loremflickr.com/400/300/pizza,food,pannier?lock=p16"
        },
        {
            "id": "p17",
            "name": "Pineapple Pizza",
            "prices": {
                "Small": 950,
                "Medium": 1750,
                "Large": 2450
            },
            "image_url": "https://loremflickr.com/400/300/pizza,food,pineapple?lock=p17"
        },
        {
            "id": "p18",
            "name": "Cheese Pizza",
            "prices": {
                "Small": 1100,
                "Medium": 1900,
                "Large": 2600
            },
            "image_url": "https://loremflickr.com/400/300/pizza,food,cheese?lock=p18"
        },
        {
            "id": "p19",
            "name": "Special Veg Pizza",
            "prices": {
                "Small": 1100,
                "Medium": 1900,
                "Large": 2600
            },
            "image_url": "https://loremflickr.com/400/300/pizza,food,veg?lock=p19"
        }
    ],
    "Rice_and_Noodles": [
        {
            "id": "r1",
            "name": "Mushroom Fried Rice (V)",
            "price": 850,
            "image_url": "https://loremflickr.com/400/300/friedrice,dish,mushroom?lock=r1"
        },
        {
            "id": "r2",
            "name": "Pannier Fried Rice (V)",
            "price": 750,
            "image_url": "https://loremflickr.com/400/300/friedrice,dish,pannier?lock=r2"
        },
        {
            "id": "r3",
            "name": "Egg Fried Rice",
            "price": 680,
            "image_url": "https://loremflickr.com/400/300/friedrice,dish,egg?lock=r3"
        },
        {
            "id": "r4",
            "name": "Chicken Fried Rice",
            "price": 800,
            "image_url": "https://loremflickr.com/400/300/friedrice,dish,chicken?lock=r4"
        },
        {
            "id": "r5",
            "name": "Seafood Fried Rice",
            "price": 950,
            "image_url": "https://loremflickr.com/400/300/friedrice,dish,seafood?lock=r5"
        },
        {
            "id": "r6",
            "name": "Mutton Fried Rice",
            "price": 1150,
            "image_url": "https://loremflickr.com/400/300/friedrice,dish,mutton?lock=r6"
        },
        {
            "id": "r7",
            "name": "Beef Fried Rice",
            "price": 1100,
            "image_url": "https://loremflickr.com/400/300/friedrice,dish,beef?lock=r7"
        },
        {
            "id": "r8",
            "name": "Mix Fried Rice",
            "price": 1100,
            "image_url": "https://loremflickr.com/400/300/friedrice,dish,mix?lock=r8"
        },
        {
            "id": "r9",
            "name": "Chicken Nasi Goreng",
            "price": 1200,
            "image_url": "https://loremflickr.com/400/300/nasigoreng,dish,chicken?lock=r9"
        },
        {
            "id": "r10",
            "name": "Sea Food Nasi Goreng",
            "price": 1300,
            "image_url": "https://loremflickr.com/400/300/nasigoreng,dish,sea?lock=r10"
        },
        {
            "id": "r11",
            "name": "Mix Nasi Goreng",
            "price": 1400,
            "image_url": "https://loremflickr.com/400/300/nasigoreng,dish,mix?lock=r11"
        },
        {
            "id": "r12",
            "name": "Vegetable Noodles",
            "price": 600,
            "image_url": "https://loremflickr.com/400/300/noodles,dish,vegetable?lock=r12"
        },
        {
            "id": "r13",
            "name": "Egg Noodles",
            "price": 700,
            "image_url": "https://loremflickr.com/400/300/noodles,dish,egg?lock=r13"
        },
        {
            "id": "r14",
            "name": "Panner Noodles",
            "price": 800,
            "image_url": "https://loremflickr.com/400/300/noodles,dish,panner?lock=r14"
        },
        {
            "id": "r15",
            "name": "Veg Briyani",
            "price": 700,
            "image_url": "https://loremflickr.com/400/300/biryani,dish,veg?lock=r15"
        },
        {
            "id": "r16",
            "name": "Panner Briyani (V)",
            "price": 850,
            "image_url": "https://loremflickr.com/400/300/biryani,dish,panner?lock=r16"
        },
        {
            "id": "r17",
            "name": "Egg Briyani",
            "price": 800,
            "image_url": "https://loremflickr.com/400/300/biryani,dish,egg?lock=r17"
        },
        {
            "id": "r18",
            "name": "Chicken Briyani",
            "price": 1050,
            "image_url": "https://loremflickr.com/400/300/biryani,dish,chicken?lock=r18"
        }
    ],
    "Local_Favorites": [
        {
            "id": "k1",
            "name": "Vegetable Kottu",
            "price": 630,
            "image_url": "https://loremflickr.com/400/300/kottu,streetfood,vegetable?lock=k1"
        },
        {
            "id": "k2",
            "name": "Egg Kottu",
            "price": 750,
            "image_url": "https://loremflickr.com/400/300/kottu,streetfood,egg?lock=k2"
        },
        {
            "id": "k3",
            "name": "Panner Kottu (V)",
            "price": 750,
            "image_url": "https://loremflickr.com/400/300/kottu,streetfood,panner?lock=k3"
        },
        {
            "id": "k4",
            "name": "Chicken Kottu",
            "price": 880,
            "image_url": "https://loremflickr.com/400/300/kottu,streetfood,chicken?lock=k4"
        },
        {
            "id": "k5",
            "name": "Seafood Kottu",
            "price": 950,
            "image_url": "https://loremflickr.com/400/300/kottu,streetfood,seafood?lock=k5"
        },
        {
            "id": "k6",
            "name": "Mix Kottu",
            "price": 1050,
            "image_url": "https://loremflickr.com/400/300/kottu,streetfood,mix?lock=k6"
        },
        {
            "id": "k7",
            "name": "Mutton Kottu",
            "price": 1200,
            "image_url": "https://loremflickr.com/400/300/kottu,streetfood,mutton?lock=k7"
        },
        {
            "id": "k8",
            "name": "Beef Kottu",
            "price": 1100,
            "image_url": "https://loremflickr.com/400/300/kottu,streetfood,beef?lock=k8"
        },
        {
            "id": "k9",
            "name": "Chicken Cheese Kottu",
            "price": 1300,
            "image_url": "https://loremflickr.com/400/300/kottu,streetfood,chicken?lock=k9"
        },
        {
            "id": "k10",
            "name": "Sea Food Cheese Kottu",
            "price": 1430,
            "image_url": "https://loremflickr.com/400/300/kottu,streetfood,sea?lock=k10"
        },
        {
            "id": "c1",
            "name": "Plain Naan",
            "price": 330,
            "image_url": "https://loremflickr.com/400/300/naan,flatbread,plain?lock=c1"
        },
        {
            "id": "c2",
            "name": "Butter Naan",
            "price": 350,
            "image_url": "https://loremflickr.com/400/300/naan,flatbread,butter?lock=c2"
        },
        {
            "id": "c3",
            "name": "Garlic Naan",
            "price": 400,
            "image_url": "https://loremflickr.com/400/300/naan,flatbread,garlic?lock=c3"
        },
        {
            "id": "c4",
            "name": "Cheese Naan",
            "price": 450,
            "image_url": "https://loremflickr.com/400/300/naan,flatbread,cheese?lock=c4"
        },
        {
            "id": "c5",
            "name": "Kadai Paneer (V)",
            "price": 1100,
            "image_url": "https://loremflickr.com/400/300/food,cooked,kadai?lock=c5"
        },
        {
            "id": "c6",
            "name": "Kadai Mushroom (V)",
            "price": 1100,
            "image_url": "https://loremflickr.com/400/300/food,cooked,kadai?lock=c6"
        },
        {
            "id": "c7",
            "name": "Paneer Butter Masala (V)",
            "price": 1300,
            "image_url": "https://loremflickr.com/400/300/curry,dish,paneer?lock=c7"
        },
        {
            "id": "c8",
            "name": "Egg Butter Masala",
            "price": 1100,
            "image_url": "https://loremflickr.com/400/300/curry,dish,egg?lock=c8"
        },
        {
            "id": "c9",
            "name": "Chicken Butter Masala",
            "price": 1300,
            "image_url": "https://loremflickr.com/400/300/curry,dish,chicken?lock=c9"
        },
        {
            "id": "c10",
            "name": "Chettinad Chicken",
            "price": 1350,
            "image_url": "https://loremflickr.com/400/300/curry,dish,chettinad?lock=c10"
        },
        {
            "id": "c11",
            "name": "Kadai Chicken",
            "price": 1380,
            "image_url": "https://loremflickr.com/400/300/food,cooked,kadai?lock=c11"
        },
        {
            "id": "c12",
            "name": "Chicken Kurma",
            "price": 1380,
            "image_url": "https://loremflickr.com/400/300/curry,dish,chicken?lock=c12"
        },
        {
            "id": "c13",
            "name": "Butter Chicken Masala",
            "prices": {
                "Half": 850,
                "Full": 1400
            },
            "image_url": "https://loremflickr.com/400/300/curry,dish,butter?lock=c13"
        },
        {
            "id": "c14",
            "name": "Chicken Tikka Masala",
            "price": 1400,
            "image_url": "https://loremflickr.com/400/300/curry,dish,chicken?lock=c14"
        },
        {
            "id": "c15",
            "name": "Beef Butter Masala / Chettinad",
            "price": 1700,
            "image_url": "https://loremflickr.com/400/300/curry,dish,beef?lock=c15"
        },
        {
            "id": "c16",
            "name": "Mutton Butter Masala / Chettinad",
            "price": 1900,
            "image_url": "https://loremflickr.com/400/300/curry,dish,mutton?lock=c16"
        },
        {
            "id": "c17",
            "name": "Prawn Masala / Chettinad",
            "price": 1700,
            "image_url": "https://loremflickr.com/400/300/curry,dish,prawn?lock=c17"
        },
        {
            "id": "t1",
            "name": "Tandoori Chicken",
            "prices": {
                "Quarter": 950,
                "Half": 1600,
                "Full": 3000
            },
            "image_url": "https://loremflickr.com/400/300/tandoori,cooked,chicken?lock=t1"
        }
    ],
    "Soups_and_Sides": [
        {
            "id": "s1",
            "name": "French Fry",
            "price": 850,
            "image_url": "https://loremflickr.com/400/300/food,cooked,french?lock=s1"
        },
        {
            "id": "s2",
            "name": "Chicken 65",
            "price": 950,
            "image_url": "https://loremflickr.com/400/300/food,cooked,chicken?lock=s2"
        },
        {
            "id": "s3",
            "name": "Chicken Deviled",
            "price": 1000,
            "image_url": "https://loremflickr.com/400/300/food,cooked,chicken?lock=s3"
        },
        {
            "id": "s4",
            "name": "Chicken Popcorn",
            "price": 1000,
            "image_url": "https://loremflickr.com/400/300/food,cooked,chicken?lock=s4"
        },
        {
            "id": "s5",
            "name": "Boiled Egg",
            "price": 100,
            "image_url": "https://loremflickr.com/400/300/food,cooked,boiled?lock=s5"
        },
        {
            "id": "s6",
            "name": "Beef Devled",
            "price": 1300,
            "image_url": "https://loremflickr.com/400/300/food,cooked,beef?lock=s6"
        },
        {
            "id": "o1",
            "name": "Egg Omelette",
            "price": 250,
            "image_url": "https://loremflickr.com/400/300/omelette,cooked,egg?lock=o1"
        },
        {
            "id": "o2",
            "name": "Chicken Omelette",
            "price": 500,
            "image_url": "https://loremflickr.com/400/300/omelette,cooked,chicken?lock=o2"
        },
        {
            "id": "o3",
            "name": "Chees Omelette",
            "price": 500,
            "image_url": "https://loremflickr.com/400/300/omelette,cooked,chees?lock=o3"
        },
        {
            "id": "o4",
            "name": "Mix Omelette",
            "price": 680,
            "image_url": "https://loremflickr.com/400/300/omelette,cooked,mix?lock=o4"
        },
        {
            "id": "sp1",
            "name": "Vegetable Soup",
            "price": 330,
            "image_url": "https://loremflickr.com/400/300/soup,cooked,vegetable?lock=sp1"
        },
        {
            "id": "sp2",
            "name": "Mushroom Soup",
            "price": 350,
            "image_url": "https://loremflickr.com/400/300/soup,cooked,mushroom?lock=sp2"
        },
        {
            "id": "sp3",
            "name": "Egg Soup",
            "price": 350,
            "image_url": "https://loremflickr.com/400/300/soup,cooked,egg?lock=sp3"
        },
        {
            "id": "sp4",
            "name": "Chicken Soup",
            "price": 380,
            "image_url": "https://loremflickr.com/400/300/soup,cooked,chicken?lock=sp4"
        },
        {
            "id": "sp5",
            "name": "Seafood Soup",
            "price": 420,
            "image_url": "https://loremflickr.com/400/300/soup,cooked,seafood?lock=sp5"
        },
        {
            "id": "sp6",
            "name": "Mixed Soup",
            "price": 480,
            "image_url": "https://loremflickr.com/400/300/soup,cooked,mixed?lock=sp6"
        },
        {
            "id": "sa1",
            "name": "Onion Salad",
            "price": 450,
            "image_url": "https://loremflickr.com/400/300/salad,plate,onion?lock=sa1"
        },
        {
            "id": "sa2",
            "name": "Fresh Garaden Salad",
            "price": 500,
            "image_url": "https://loremflickr.com/400/300/salad,plate,fresh?lock=sa2"
        },
        {
            "id": "sa3",
            "name": "Chicken Salad",
            "price": 850,
            "image_url": "https://loremflickr.com/400/300/salad,plate,chicken?lock=sa3"
        },
        {
            "id": "sa4",
            "name": "Sea Food Salad",
            "price": 900,
            "image_url": "https://loremflickr.com/400/300/salad,plate,sea?lock=sa4"
        },
        {
            "id": "cc1",
            "name": "Crispy Chicken",
            "prices": {
                "1 Piece": 480,
                "2 Pieces": 900,
                "4 Pieces": 1700,
                "8 Pieces": 3300
            },
            "image_url": "https://loremflickr.com/400/300/food,cooked,crispy?lock=cc1"
        }
    ],
    "Drinks_and_Desserts": [
        {
            "id": "d1",
            "name": "Lemon Juice",
            "price": 300,
            "image_url": "https://loremflickr.com/400/300/drink,beverage,lemon?lock=d1"
        },
        {
            "id": "d2",
            "name": "Lemon With Mint",
            "price": 330,
            "image_url": "https://loremflickr.com/400/300/food,cooked,lemon?lock=d2"
        },
        {
            "id": "d3",
            "name": "Water Melone",
            "price": 350,
            "image_url": "https://loremflickr.com/400/300/food,cooked,water?lock=d3"
        },
        {
            "id": "d4",
            "name": "Papaya",
            "price": 350,
            "image_url": "https://loremflickr.com/400/300/food,cooked,papaya?lock=d4"
        },
        {
            "id": "d5",
            "name": "Woodapple",
            "price": 350,
            "image_url": "https://loremflickr.com/400/300/food,cooked,woodapple?lock=d5"
        },
        {
            "id": "d6",
            "name": "Pineapple",
            "price": 400,
            "image_url": "https://loremflickr.com/400/300/food,cooked,pineapple?lock=d6"
        },
        {
            "id": "d7",
            "name": "Mango",
            "price": 400,
            "image_url": "https://loremflickr.com/400/300/food,cooked,mango?lock=d7"
        },
        {
            "id": "d8",
            "name": "Orange",
            "price": 450,
            "image_url": "https://loremflickr.com/400/300/food,cooked,orange?lock=d8"
        },
        {
            "id": "d9",
            "name": "Faloda",
            "price": 380,
            "image_url": "https://loremflickr.com/400/300/drink,beverage,faloda?lock=d9"
        },
        {
            "id": "d10",
            "name": "Milk Shake",
            "price": 430,
            "image_url": "https://loremflickr.com/400/300/drink,beverage,milk?lock=d10"
        },
        {
            "id": "d11",
            "name": "Ice Cream",
            "price": 380,
            "image_url": "https://loremflickr.com/400/300/dessert,sweet,ice?lock=d11"
        },
        {
            "id": "d12",
            "name": "Fruit & Nut Ice Cream",
            "price": 430,
            "image_url": "https://loremflickr.com/400/300/dessert,sweet,fruit,nut?lock=d12"
        },
        {
            "id": "d13",
            "name": "Chocolate Lava Cake",
            "price": 300,
            "image_url": "https://loremflickr.com/400/300/dessert,sweet,chocolate?lock=d13"
        },
        {
            "id": "d14",
            "name": "Browneis With Ice Cream",
            "price": 450,
            "image_url": "https://loremflickr.com/400/300/dessert,sweet,browneis?lock=d14"
        },
        {
            "id": "d15",
            "name": "Nes Cafe",
            "price": 150,
            "image_url": "https://loremflickr.com/400/300/drink,beverage,nes?lock=d15"
        },
        {
            "id": "d16",
            "name": "Nest Tea",
            "price": 150,
            "image_url": "https://loremflickr.com/400/300/drink,beverage,nest?lock=d16"
        },
        {
            "id": "d17",
            "name": "Green Tea",
            "price": 100,
            "image_url": "https://loremflickr.com/400/300/drink,beverage,green?lock=d17"
        },
        {
            "id": "d18",
            "name": "Plan Tea",
            "price": 100,
            "image_url": "https://loremflickr.com/400/300/drink,beverage,plan?lock=d18"
        }
    ]
}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/menu')
def menu_page():
    return render_template('menu_page.html')

@app.route('/Images/<path:filename>')
def serve_custom_images(filename):
    return send_from_directory('Images', filename)

@app.route('/contact')
def contact_page():
    return render_template('index.html')

@app.route('/api/menu', methods=['GET'])
def get_menu():
    """Returns the full menu database."""
    try:
        return jsonify({"status": "success", "data": MENU_DATA}), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

def send_order_email(order_id, total, items, pdf_base64=None):
    """Sends an email with order details and optionally an attached PDF receipt."""
    recipient = "heshck@gmail.com"
    subject = f"New Order Placed - {order_id}"
    
    # Compose text summary
    body = f"========================================\n"
    body += f"         STAR PIZZA HOUSE ORDER\n"
    body += f"========================================\n"
    body += f"Order ID:  {order_id}\n"
    import datetime
    body += f"Date:      {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
    body += f"Address:   No-33, Jaffna Road, Vavuniya, Sri Lanka\n\n"
    body += f"ITEMS ORDERED:\n"
    for item in items:
        name = item.get('name', '')
        size = item.get('size', '')
        price = item.get('price', 0)
        qty = item.get('quantity', 1)
        subtotal = price * qty
        body += f"- {qty}x {name} ({size}) - Rs. {price} x {qty} = Rs. {subtotal}\n"
    body += f"========================================\n"
    body += f"GRAND TOTAL: Rs. {total}\n"
    body += f"========================================\n"
    
    # Retrieve SMTP Config
    smtp_server = os.getenv("SMTP_SERVER", "smtp.gmail.com")
    smtp_port = int(os.getenv("SMTP_PORT", "587"))
    smtp_user = os.getenv("SMTP_USER", "")
    smtp_password = os.getenv("SMTP_PASSWORD", "")
    
    # Prepare MIME Message
    msg = MIMEMultipart()
    msg['From'] = smtp_user if smtp_user else "no-reply@starpizzahouse.com"
    msg['To'] = recipient
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))
    
    # Attach PDF if present
    if pdf_base64:
        try:
            pdf_bytes = base64.b64decode(pdf_base64)
            attachment = MIMEApplication(pdf_bytes, _subtype="pdf")
            attachment.add_header('Content-Disposition', 'attachment', filename=f"Star_Pizza_House_Receipt_{order_id}.pdf")
            msg.attach(attachment)
            print(f"Successfully attached PDF receipt for {order_id}")
        except Exception as ex:
            print(f"Failed to attach PDF to email: {ex}")
            
    # Send via SMTP
    if not smtp_user or not smtp_password:
        print("\n=== [MOCK EMAIL SERVICE] ===")
        print(f"To: {recipient}")
        print(f"Subject: {subject}")
        print(f"Body:\n{body}")
        if pdf_base64:
            print("[Attachment: PDF receipt successfully encoded]")
        print("============================\n")
        print("Notice: SMTP credentials not set in environment variables. Email mock-printed to console.")
        return True, "Mock sent (no credentials)"
        
    try:
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()
        server.login(smtp_user, smtp_password)
        server.sendmail(msg['From'], recipient, msg.as_string())
        server.quit()
        print(f"Email successfully sent to {recipient} for {order_id}")
        return True, "Email sent successfully"
    except Exception as e:
        print(f"SMTP failed to send email to {recipient}: {e}")
        return False, str(e)

@app.route('/api/order', methods=['POST'])
def place_order():
    """Safely process order and deliver receipt email."""
    try:
        data = request.get_json()
        if not data or 'items' not in data:
            return jsonify({"status": "error", "message": "No items in the order."}), 400
        
        # Calculate totals
        total = sum(item.get('price', 0) * item.get('quantity', 1) for item in data['items'])
        order_id = data.get('order_id', 'ORD' + str(hash(str(data)))[-5:])
        pdf_base64 = data.get('pdf_base64')
        
        # Send Email
        success, mail_msg = send_order_email(order_id, total, data['items'], pdf_base64)
        
        return jsonify({
            "status": "success", 
            "message": "Order placed successfully!", 
            "order_id": order_id,
            "total_charged": total,
            "mail_status": mail_msg
        }), 201
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route('/api/contact', methods=['POST'])
def submit_contact():
    """Safely process contact form simulation."""
    try:
        data = request.get_json()
        if not data or 'name' not in data or 'email' not in data or 'message' not in data:
            return jsonify({"status": "error", "message": "Incomplete contact form details."}), 400
        
        # Simulate saving message to database...
        return jsonify({
            "status": "success", 
            "message": "Thank you for reaching out, " + data['name'] + "! We will get back to you shortly."
        }), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
