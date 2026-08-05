from __future__ import annotations

import json
import random
from datetime import datetime, timedelta
from pathlib import Path

import pandas as pd


RNG = random.Random(42)
ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"

BRANDS = [
    "Apple",
    "Samsung",
    "Google",
    "OnePlus",
    "Nothing",
    "Motorola",
    "Xiaomi",
    "Vivo",
    "Oppo",
    "Realme",
    "iQOO",
]

TARGET_COUNTS = {
    "Apple": 18,
    "Samsung": 22,
    "Google": 16,
    "OnePlus": 18,
    "Nothing": 14,
    "Motorola": 20,
    "Xiaomi": 24,
    "Vivo": 18,
    "Oppo": 18,
    "Realme": 16,
    "iQOO": 16,
}

APPLE_MODELS = [
    "iPhone 15",
    "iPhone 15 Plus",
    "iPhone 15 Pro",
    "iPhone 15 Pro Max",
    "iPhone 14",
    "iPhone 14 Plus",
    "iPhone 14 Pro",
    "iPhone 14 Pro Max",
    "iPhone 13",
    "iPhone 13 mini",
    "iPhone 13 Pro",
    "iPhone 13 Pro Max",
    "iPhone SE (2022)",
    "iPhone 12",
    "iPhone 12 mini",
    "iPhone 12 Pro",
    "iPhone 12 Pro Max",
    "iPhone 11",
]

SAMSUNG_MODELS = [
    "Galaxy S24",
    "Galaxy S24+",
    "Galaxy S24 Ultra",
    "Galaxy S23",
    "Galaxy S23+",
    "Galaxy S23 Ultra",
    "Galaxy S22",
    "Galaxy A55",
    "Galaxy A35",
    "Galaxy A25",
    "Galaxy A15",
    "Galaxy M55",
    "Galaxy M35",
    "Galaxy M14",
    "Galaxy F54",
    "Galaxy Z Flip5",
    "Galaxy Z Fold5",
    "Galaxy S21 FE",
    "Galaxy A54",
    "Galaxy A34",
    "Galaxy M54",
    "Galaxy A24",
]

GOOGLE_MODELS = [
    "Pixel 8",
    "Pixel 8 Pro",
    "Pixel 8a",
    "Pixel 7",
    "Pixel 7 Pro",
    "Pixel 7a",
    "Pixel 6",
    "Pixel 6 Pro",
    "Pixel 6a",
    "Pixel Fold",
    "Pixel 5",
    "Pixel 4a",
    "Pixel 4a 5G",
    "Pixel 5a",
    "Pixel 6a Graphite",
    "Pixel 7a Coral",
]

ONEPLUS_MODELS = [
    "OnePlus 12",
    "OnePlus 12R",
    "OnePlus 11",
    "OnePlus 11R",
    "OnePlus 10 Pro",
    "OnePlus 10T",
    "OnePlus Nord 4",
    "OnePlus Nord 3",
    "OnePlus Nord CE4",
    "OnePlus Nord CE3",
    "OnePlus Nord N30",
    "OnePlus Open",
    "OnePlus 9",
    "OnePlus 9 Pro",
    "OnePlus 8T",
    "OnePlus Nord 2T",
    "OnePlus Nord CE2",
    "OnePlus 10R",
]

NOTHING_MODELS = [
    "Phone (2)",
    "Phone (2a)",
    "Phone (1)",
    "Phone (2a) Plus",
    "Phone (3) Prototype",
    "Phone (2) White",
    "Phone (2) Gray",
    "Phone (1) Black",
    "Phone (1) White",
    "Phone (2a) Blue",
    "Phone (2a) Black",
    "Phone (2a) Milk",
    "Phone (2) Special Edition",
    "Phone (1) Limited",
]

MOTOROLA_MODELS = [
    "Edge 50 Pro",
    "Edge 50 Fusion",
    "Edge 40",
    "Edge 40 Neo",
    "Edge 30",
    "Edge 30 Fusion",
    "Moto G84",
    "Moto G73",
    "Moto G54",
    "Moto G34",
    "Moto G14",
    "Moto G Power 5G",
    "Razr 50",
    "Razr 40",
    "Razr 40 Ultra",
    "Moto G Stylus 5G",
    "Edge 20 Pro",
    "Moto G82",
    "Moto G72",
    "Moto G62",
]

XIAOMI_MODELS = [
    "Xiaomi 14",
    "Xiaomi 14 Pro",
    "Xiaomi 13",
    "Xiaomi 13 Pro",
    "Xiaomi 12",
    "Xiaomi 12 Pro",
    "Redmi Note 13 Pro+",
    "Redmi Note 13 Pro",
    "Redmi Note 13",
    "Redmi Note 12 Pro+",
    "Redmi Note 12 Pro",
    "Redmi Note 12",
    "Redmi 13C",
    "Redmi 12 5G",
    "Poco X6 Pro",
    "Poco X6",
    "Poco F6",
    "Poco F5",
    "Poco M6 Pro",
    "Poco C65",
    "Xiaomi 11T Pro",
    "Xiaomi 11 Lite NE",
    "Redmi K70",
    "Redmi K60",
]

VIVO_MODELS = [
    "Vivo X100",
    "Vivo X100 Pro",
    "Vivo V30 Pro",
    "Vivo V30",
    "Vivo V29",
    "Vivo V27",
    "Vivo T3",
    "Vivo T2 Pro",
    "Vivo T2",
    "Vivo Y200",
    "Vivo Y100",
    "Vivo Y58",
    "Vivo Y36",
    "Vivo X90",
    "Vivo X80",
    "Vivo V25 Pro",
    "Vivo T1 5G",
    "Vivo Y27",
]

OPPO_MODELS = [
    "Oppo Find X7",
    "Oppo Find X6",
    "Oppo Reno 12 Pro",
    "Oppo Reno 12",
    "Oppo Reno 11 Pro",
    "Oppo Reno 11",
    "Oppo Reno 10 Pro",
    "Oppo Reno 10",
    "Oppo F27 Pro+",
    "Oppo F25 Pro",
    "Oppo F23",
    "Oppo A79",
    "Oppo A59",
    "Oppo A78",
    "Oppo A58",
    "Oppo Find N3 Flip",
    "Oppo Find N2 Flip",
    "Oppo Reno 8T",
]

REALME_MODELS = [
    "Realme GT 6",
    "Realme GT 6T",
    "Realme GT Neo 5",
    "Realme 12 Pro+",
    "Realme 12 Pro",
    "Realme 12+",
    "Realme 11 Pro+",
    "Realme 11 Pro",
    "Realme Narzo 70 Pro",
    "Realme Narzo 70",
    "Realme Narzo N65",
    "Realme C67",
    "Realme C55",
    "Realme 10 Pro+",
    "Realme 9 Pro+",
    "Realme GT Master Edition",
]

IQOO_MODELS = [
    "iQOO 12",
    "iQOO 11",
    "iQOO Neo 9 Pro",
    "iQOO Neo 7 Pro",
    "iQOO Neo 7",
    "iQOO Z9",
    "iQOO Z7 Pro",
    "iQOO Z7",
    "iQOO Z6",
    "iQOO Z6 Lite",
    "iQOO 9",
    "iQOO 9 Pro",
    "iQOO 7 Legend",
    "iQOO Neo 6",
    "iQOO Z5",
    "iQOO Neo 10 Concept",
]

MODEL_BANK = {
    "Apple": APPLE_MODELS,
    "Samsung": SAMSUNG_MODELS,
    "Google": GOOGLE_MODELS,
    "OnePlus": ONEPLUS_MODELS,
    "Nothing": NOTHING_MODELS,
    "Motorola": MOTOROLA_MODELS,
    "Xiaomi": XIAOMI_MODELS,
    "Vivo": VIVO_MODELS,
    "Oppo": OPPO_MODELS,
    "Realme": REALME_MODELS,
    "iQOO": IQOO_MODELS,
}

PREMIUM_CHIPS = [
    "Snapdragon 8 Gen 3",
    "Snapdragon 8 Gen 2",
    "Dimensity 9300",
    "Dimensity 9200+",
]

MID_CHIPS = [
    "Snapdragon 7+ Gen 3",
    "Snapdragon 7 Gen 3",
    "Snapdragon 7s Gen 2",
    "Dimensity 8300 Ultra",
    "Dimensity 8200",
    "Exynos 1480",
    "Tensor G2",
]

BUDGET_CHIPS = [
    "Snapdragon 6 Gen 1",
    "Snapdragon 695",
    "Snapdragon 4 Gen 2",
    "Dimensity 7050",
    "Dimensity 6100+",
    "Helio G99",
    "Exynos 1330",
]

APPLE_CHIPS = ["Apple A17 Pro", "Apple A16 Bionic", "Apple A15 Bionic", "Apple A14 Bionic"]
GOOGLE_CHIPS = ["Tensor G3", "Tensor G2", "Tensor", "Tensor G1"]
SAMSUNG_CHIPS_PREMIUM = ["Snapdragon 8 Gen 3", "Snapdragon 8 Gen 2", "Exynos 2400"]
SAMSUNG_CHIPS_MID = ["Exynos 1480", "Exynos 1380", "Snapdragon 7 Gen 1", "Snapdragon 7s Gen 2"]

COLORS = [
    "Midnight Black",
    "Arctic White",
    "Ocean Blue",
    "Forest Green",
    "Titanium Gray",
    "Sunset Orange",
    "Lavender",
    "Crimson Red",
    "Silver Frost",
    "Sand Gold",
]

DISPLAY_TYPES = ["AMOLED", "Dynamic AMOLED 2X", "LTPO AMOLED", "OLED", "pOLED"]
IP_OPTIONS = ["IP68", "IP67", "IP54", "IP53", "No official rating"]


def pick_tier(brand: str, model: str) -> str:
    name = model.lower()
    if brand == "Apple":
        if "pro" in name or "max" in name:
            return "premium"
        if "se" in name or "11" in name:
            return "budget"
        return "mid"

    premium_keys = ["ultra", "pro", "fold", "flip", "open", "x7", "x100", "find", "gt 6", "12"]
    budget_keys = ["c", "lite", "a15", "a24", "g14", "y27", "z6", "n65"]

    if any(k in name for k in premium_keys):
        return "premium"
    if any(k in name for k in budget_keys):
        return "budget"
    return "mid"


def tier_price(tier: str, brand: str) -> int:
    premium = {
        "Apple": (899, 1599),
        "Samsung": (799, 1499),
        "Google": (699, 1399),
        "OnePlus": (649, 1299),
        "Nothing": (499, 899),
        "Motorola": (499, 1099),
        "Xiaomi": (599, 1299),
        "Vivo": (599, 1199),
        "Oppo": (649, 1299),
        "Realme": (549, 1099),
        "iQOO": (549, 1099),
    }
    mid = {
        "Apple": (599, 899),
        "Samsung": (349, 799),
        "Google": (399, 749),
        "OnePlus": (299, 699),
        "Nothing": (299, 549),
        "Motorola": (229, 499),
        "Xiaomi": (219, 599),
        "Vivo": (219, 549),
        "Oppo": (239, 599),
        "Realme": (199, 499),
        "iQOO": (229, 549),
    }
    budget = {
        "Apple": (429, 649),
        "Samsung": (149, 349),
        "Google": (249, 449),
        "OnePlus": (179, 349),
        "Nothing": (199, 349),
        "Motorola": (129, 299),
        "Xiaomi": (109, 299),
        "Vivo": (119, 299),
        "Oppo": (119, 319),
        "Realme": (109, 289),
        "iQOO": (129, 319),
    }
    start, end = {"premium": premium, "mid": mid, "budget": budget}[tier][brand]
    return RNG.randint(start, end)


def build_phone_rows() -> list[dict]:
    rows: list[dict] = []
    product_id = 2001

    for brand in BRANDS:
        models = MODEL_BANK[brand]
        limit = TARGET_COUNTS[brand]
        for model in models[:limit]:
            model = model.replace(f"{brand} ", "", 1) if model.lower().startswith(brand.lower() + " ") else model
            tier = pick_tier(brand, model)
            if tier == "premium":
                if brand == "Apple":
                    processor = RNG.choice(APPLE_CHIPS[:2])
                elif brand == "Google":
                    processor = RNG.choice(GOOGLE_CHIPS[:2])
                elif brand == "Samsung":
                    processor = RNG.choice(SAMSUNG_CHIPS_PREMIUM)
                else:
                    processor = RNG.choice(PREMIUM_CHIPS)
                ram = RNG.choice([8, 12, 16])
                storage = RNG.choice([256, 512, 1024])
                refresh = RNG.choice([120, 144])
                battery = RNG.choice([4700, 4800, 5000, 5100, 5400])
                if brand == "Apple":
                    charge = RNG.choice([20, 27, 30])
                    wireless = "Yes"
                elif brand == "Google":
                    charge = RNG.choice([27, 30, 45])
                    wireless = "Yes"
                elif brand == "Samsung":
                    charge = RNG.choice([25, 45])
                    wireless = "Yes"
                else:
                    charge = RNG.choice([67, 80, 100, 120])
                    wireless = RNG.choice(["Yes", "Yes", "Yes", "No"])
                launch_year = RNG.choice([2024, 2025, 2026])
                rating = round(RNG.uniform(4.2, 4.9), 1)
                stock = RNG.randint(25, 220)
            elif tier == "mid":
                if brand == "Apple":
                    processor = RNG.choice(APPLE_CHIPS[1:])
                elif brand == "Google":
                    processor = RNG.choice(GOOGLE_CHIPS)
                elif brand == "Samsung":
                    processor = RNG.choice(SAMSUNG_CHIPS_MID)
                else:
                    processor = RNG.choice(MID_CHIPS)
                ram = RNG.choice([8, 12])
                storage = RNG.choice([128, 256, 512])
                refresh = RNG.choice([90, 120])
                battery = RNG.choice([4500, 4800, 5000, 5100, 5500])
                if brand == "Apple":
                    charge = RNG.choice([20, 27])
                    wireless = RNG.choice(["Yes", "Yes", "No"])
                elif brand == "Google":
                    charge = RNG.choice([18, 27, 30])
                    wireless = RNG.choice(["Yes", "No"])
                elif brand == "Samsung":
                    charge = RNG.choice([25, 45])
                    wireless = RNG.choice(["Yes", "No"])
                else:
                    charge = RNG.choice([33, 45, 67, 80])
                    wireless = RNG.choice(["No", "No", "Yes"])
                launch_year = RNG.choice([2022, 2023, 2024, 2025])
                rating = round(RNG.uniform(4.0, 4.8), 1)
                stock = RNG.randint(60, 480)
            else:
                if brand == "Apple":
                    processor = RNG.choice(APPLE_CHIPS[2:])
                elif brand == "Google":
                    processor = RNG.choice(["Tensor", "Tensor G1", "Snapdragon 778G"])
                elif brand == "Samsung":
                    processor = RNG.choice(["Exynos 1330", "Exynos 1280", "Snapdragon 695"])
                else:
                    processor = RNG.choice(BUDGET_CHIPS)
                ram = RNG.choice([4, 6, 8])
                storage = RNG.choice([64, 128, 256])
                refresh = RNG.choice([60, 90, 120])
                battery = RNG.choice([4500, 5000, 5200, 5500, 6000])
                if brand == "Apple":
                    charge = RNG.choice([18, 20])
                    wireless = RNG.choice(["No", "Yes"])
                else:
                    charge = RNG.choice([18, 25, 33, 45])
                    wireless = "No"
                launch_year = RNG.choice([2021, 2022, 2023, 2024, 2025])
                rating = round(RNG.uniform(3.8, 4.5), 1)
                stock = RNG.randint(120, 950)

            display_size = round(RNG.uniform(6.1, 6.9), 2)
            display_type = RNG.choice(DISPLAY_TYPES)
            rear_camera = RNG.choice([
                "50MP + 12MP + 10MP",
                "64MP + 8MP + 2MP",
                "108MP + 12MP + 8MP",
                "50MP + 50MP + 12MP",
                "200MP + 50MP + 12MP",
                "48MP + 12MP",
            ])
            front_camera = RNG.choice(["12MP", "16MP", "32MP", "50MP"]) 
            os = "iOS 18" if brand == "Apple" else RNG.choice(["Android 14", "Android 15", "Android 13"])
            supports_5g = "Yes" if (tier != "budget" or RNG.random() > 0.25) else "No"
            esim = "Yes" if (brand in {"Apple", "Google", "Samsung"} and tier != "budget") else RNG.choice(["No", "No", "Yes"])
            nfc = "Yes" if tier != "budget" else RNG.choice(["No", "Yes", "No"])
            ip_rating = RNG.choice(IP_OPTIONS)
            weight = round(RNG.uniform(172, 228), 1)
            colors = ", ".join(sorted(RNG.sample(COLORS, k=RNG.choice([3, 4]))))
            warranty = RNG.choice(["1 year manufacturer warranty", "2 years manufacturer warranty"])

            persona_line = RNG.choice([
                "balanced for work and entertainment",
                "optimized for creators and mobile photographers",
                "tuned for all-day reliability and heavy app usage",
                "designed for gaming marathons with smooth thermal control",
                "focused on clean software and fluid day-to-day performance",
            ])

            description = (
                f"The {brand} {model} combines a {display_size}-inch {display_type} panel, {processor}, "
                f"and {battery}mAh battery with {charge}W charging, {persona_line}."
            )

            feature_parts = [
                f"{display_size}-inch {display_type}",
                f"{refresh}Hz refresh",
                f"{battery}mAh battery",
                f"{charge}W fast charging",
                f"{rear_camera} rear camera",
                f"{storage}GB storage",
            ]

            pros = "; ".join(
                RNG.sample(
                    [
                        "Strong battery endurance in mixed 5G use",
                        "Reliable low-light camera output",
                        "Fast app launches and smooth multitasking",
                        "Bright outdoor display with good color calibration",
                        "Stable call quality and network handoff",
                        "Premium in-hand build confidence",
                        "Clean software with minimal bloatware",
                    ],
                    k=3,
                )
            )

            cons = "; ".join(
                RNG.sample(
                    [
                        "Can warm up during long gaming sessions",
                        "Charging brick not included in some regions",
                        "Night video stabilization could be better",
                        "Speaker bass response is average",
                        "Pre-installed apps need manual cleanup",
                        "Low-light ultrawide shots lose detail",
                        "Haptics are decent but not class-leading",
                    ],
                    k=2,
                )
            )

            rows.append(
                {
                    "product_id": product_id,
                    "brand": brand,
                    "model": model,
                    "price": float(price := tier_price(tier, brand)),
                    "processor": processor,
                    "ram": f"{ram}GB",
                    "storage": f"{storage}GB",
                    "display_size": display_size,
                    "display_type": display_type,
                    "refresh_rate": f"{refresh}Hz",
                    "battery_capacity": f"{battery}mAh",
                    "charging_speed": f"{charge}W",
                    "wireless_charging": wireless,
                    "rear_camera": rear_camera,
                    "front_camera": front_camera,
                    "operating_system": os,
                    "5g": supports_5g,
                    "esim": esim,
                    "nfc": nfc,
                    "ip_rating": ip_rating,
                    "weight": f"{weight}g",
                    "colors": colors,
                    "launch_year": launch_year,
                    "warranty": warranty,
                    "stock": stock,
                    "rating": rating,
                    "description": description,
                    "key_features": " | ".join(feature_parts),
                    "pros": pros,
                    "cons": cons,
                }
            )
            product_id += 1

    return rows


def build_reviews(phones: pd.DataFrame, n_reviews: int = 5600) -> pd.DataFrame:
    topics = [
        "battery",
        "camera",
        "display",
        "gaming",
        "heating",
        "charging",
        "software updates",
        "performance",
        "speakers",
        "build quality",
        "network issues",
    ]

    positive_lines = {
        "battery": "battery backup easily lasts a full day with 5G and maps",
        "camera": "camera tuning delivers crisp portraits and natural skin tones",
        "display": "display is bright enough outdoors and colors look balanced",
        "gaming": "gaming frame rates stay stable in long multiplayer sessions",
        "heating": "heating is controlled better than I expected under load",
        "charging": "charging speed is genuinely fast and practical",
        "software updates": "software updates have been consistent and smooth",
        "performance": "performance remains snappy even with many apps open",
        "speakers": "speakers are loud and clear for videos",
        "build quality": "build quality feels premium with tight buttons",
        "network issues": "network handoff is reliable with no random drops",
    }

    neutral_lines = {
        "battery": "battery is decent but depends heavily on refresh-rate settings",
        "camera": "camera is good in daylight but average indoors",
        "display": "display quality is fine though auto-brightness can be aggressive",
        "gaming": "gaming is smooth for most titles but ultra settings fluctuate",
        "heating": "heating is noticeable only in long camera or gaming use",
        "charging": "charging is good but cable quality matters",
        "software updates": "software updates are okay but rollout timing varies",
        "performance": "performance is stable for daily use",
        "speakers": "speakers are acceptable for casual media",
        "build quality": "build quality is solid for the price range",
        "network issues": "network issues appeared in one location but improved after reboot",
    }

    negative_lines = {
        "battery": "battery drains faster than expected on mobile data",
        "camera": "camera processing sometimes over-sharpens faces",
        "display": "display peak brightness could be higher outdoors",
        "gaming": "gaming performance drops after extended sessions",
        "heating": "heating becomes uncomfortable during long video recording",
        "charging": "charging speed is slower than the marketing claim",
        "software updates": "software updates are delayed and occasionally buggy",
        "performance": "performance stutters appear when switching heavy apps",
        "speakers": "speakers sound thin at high volume",
        "build quality": "build quality is good overall but back panel scratches quickly",
        "network issues": "network issues include random 5G to 4G drops",
    }

    sentiments = ["positive", "neutral", "negative"]
    sentiment_weights = [0.62, 0.21, 0.17]

    review_rows: list[dict] = []
    start_date = datetime(2024, 1, 1)
    date_span_days = (datetime(2026, 8, 1) - start_date).days

    for idx in range(1, n_reviews + 1):
        row = phones.sample(1, random_state=RNG.randint(1, 10_000_000)).iloc[0]
        product_id = int(row["product_id"])
        model_name = f"{row['brand']} {row['model']}"

        sentiment = RNG.choices(sentiments, weights=sentiment_weights, k=1)[0]
        primary, secondary = RNG.sample(topics, k=2)

        if sentiment == "positive":
            rating = RNG.choices([4, 5], weights=[0.45, 0.55], k=1)[0]
            line_map = positive_lines
            title_prefix = RNG.choice(["Excellent", "Very happy with", "Impressed by", "Great value"])
            helpful = RNG.randint(3, 140)
        elif sentiment == "neutral":
            rating = RNG.choices([3, 4], weights=[0.65, 0.35], k=1)[0]
            line_map = neutral_lines
            title_prefix = RNG.choice(["Good but mixed", "Decent overall", "Solid with caveats", "Balanced choice"])
            helpful = RNG.randint(1, 70)
        else:
            rating = RNG.choices([1, 2, 3], weights=[0.2, 0.35, 0.45], k=1)[0]
            line_map = negative_lines
            title_prefix = RNG.choice(["Needs improvement", "Disappointed with", "Could be better", "Not as expected"])
            helpful = RNG.randint(0, 95)

        title = f"{title_prefix} {primary} and {secondary}"

        text = (
            f"Using {model_name} for three weeks: the {line_map[primary]}. "
            f"Also, the {line_map[secondary]}. "
            f"For day-to-day calls, camera use, and commute streaming, it feels "
            f"{'reliable' if sentiment == 'positive' else 'acceptable' if sentiment == 'neutral' else 'inconsistent'} overall."
        )

        verified = RNG.choices(["Yes", "No"], weights=[0.87, 0.13], k=1)[0]
        review_date = (start_date + timedelta(days=RNG.randint(0, date_span_days))).date().isoformat()

        review_rows.append(
            {
                "review_id": f"R{idx:05d}",
                "product_id": product_id,
                "rating": rating,
                "review_title": title,
                "review_text": text,
                "sentiment": sentiment,
                "verified_purchase": verified,
                "review_date": review_date,
                "helpful_votes": helpful,
            }
        )

    return pd.DataFrame(review_rows)


def build_faq_rows() -> list[dict]:
    faqs = [
        ("warranty", "What warranty is included with smartphones?", "All smartphones include a standard manufacturer warranty. Most devices have 1 year coverage; selected premium models include 2 years. Warranty covers hardware defects under normal usage."),
        ("returns", "What is the return window for smartphones?", "You can request a return within 7 days of delivery for eligible devices. The phone must be in original condition with accessories and packaging."),
        ("exchange", "Can I exchange my phone if I change my mind?", "Exchange is available within 7 days if stock is available and the device is undamaged. Price difference is adjusted at checkout."),
        ("delivery", "How long does delivery take?", "Metro cities are typically delivered in 1-2 business days, while non-metro and remote regions may take 3-6 business days."),
        ("emi", "Do you provide EMI options?", "Yes. EMI is available on major credit cards, select debit cards, and supported UPI-based monthly payment providers."),
        ("accessories", "Are charger and case included in the box?", "In-box accessories vary by model. Most phones include a cable; selected brands include a charging adapter and protective case."),
        ("repair", "How do I get my device repaired?", "You can book service through brand-authorized centers. Pickup support is available in select cities for in-warranty devices."),
        ("software updates", "How long are software updates provided?", "Update policy depends on brand and model tier. Flagship models usually receive longer Android or iOS version and security support."),
        ("accidental damage", "Is accidental damage covered under warranty?", "Standard warranty does not cover accidental damage. Optional protection plans may include screen breakage and liquid damage."),
        ("water damage", "Are phones covered for water damage?", "IP ratings indicate resistance levels, not guaranteed waterproofing. Water damage is generally excluded unless covered by protection plans."),
        ("warranty", "What documents are needed for warranty claims?", "Keep your digital invoice and IMEI details ready. Authorized service centers verify purchase date and serial number before processing."),
        ("delivery", "Can I schedule delivery for a specific date?", "Scheduled delivery is available for selected PIN codes and products during checkout."),
        ("emi", "Can I pre-close EMI without penalty?", "Pre-closure policies depend on issuing bank or finance partner. Most plans allow closure with minimal processing charges."),
        ("repair", "Will data be erased during repairs?", "Some repairs require software reinstallation. Always back up data before handing over your device."),
        ("accessories", "Do you sell original accessories separately?", "Yes, original chargers, cables, screen protectors, and cases are available for most listed smartphone models."),
    ]

    rows = []
    for i, (topic, q, a) in enumerate(faqs, start=1):
        rows.append({
            "faq_id": f"F{i:03d}",
            "topic": topic,
            "question": q,
            "answer": a,
        })
    return rows


def build_recommendation_rules(phones: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    use_cases = [
        "Budget",
        "Camera",
        "Gaming",
        "Battery",
        "Performance",
        "Business",
        "Student",
        "Photography",
        "Premium",
        "Flagship",
        "Midrange",
    ]

    phones = phones.copy()
    phones["price_num"] = phones["price"].astype(float)
    phones["rating_num"] = phones["rating"].astype(float)

    rules_rows = []
    rules_json = {"rules": {}}

    for _, row in phones.iterrows():
        pid = str(int(row["product_id"]))
        price = row["price_num"]
        model = row["model"]
        brand = row["brand"]

        if price >= 800:
            use_case = RNG.choice(["Premium", "Flagship", "Performance", "Photography"])
            candidates = phones[(phones["price_num"] >= 650) & (phones["product_id"] != row["product_id"])]
        elif price >= 350:
            use_case = RNG.choice(["Midrange", "Business", "Camera", "Battery"])
            candidates = phones[(phones["price_num"] >= 280) & (phones["price_num"] <= 900) & (phones["product_id"] != row["product_id"])]
        else:
            use_case = RNG.choice(["Budget", "Student", "Battery"])
            candidates = phones[(phones["price_num"] <= 500) & (phones["product_id"] != row["product_id"])]

        candidates = candidates.sort_values(["rating_num", "price_num"], ascending=[False, True]).head(20)
        pick = candidates.sample(n=min(3, len(candidates)), random_state=RNG.randint(1, 99_999))

        rules_json["rules"][pid] = []

        for rank, (_, rec) in enumerate(pick.iterrows(), start=1):
            rec_pid = str(int(rec["product_id"]))
            rec_name = f"{rec['brand']} {rec['model']}"
            reason = (
                f"Great for {use_case.lower()} needs with {rec['processor']}, {rec['battery_capacity']}, "
                f"and a {rec['refresh_rate']} display at a competitive price."
            )

            rules_rows.append(
                {
                    "product_id": pid,
                    "use_case": use_case,
                    "recommended_product_id": rec_pid,
                    "recommended_brand": rec["brand"],
                    "recommended_model": rec["model"],
                    "priority": rank,
                    "reason": reason,
                }
            )

            rules_json["rules"][pid].append(
                {
                    "product_id": rec_pid,
                    "reason": reason,
                }
            )

    return pd.DataFrame(rules_rows), rules_json


def build_catalog_for_app(phones: pd.DataFrame) -> pd.DataFrame:
    catalog_rows = []
    for _, row in phones.iterrows():
        catalog_rows.append(
            {
                "product_id": int(row["product_id"]),
                "name": f"{row['brand']} {row['model']}",
                "category": "Electronics",
                "brand": row["brand"],
                "price": float(row["price"]),
                "rating": float(row["rating"]),
                "features": " | ".join([
                    str(row["processor"]),
                    str(row["ram"]),
                    str(row["storage"]),
                    str(row["display_type"]),
                    str(row["refresh_rate"]),
                    str(row["battery_capacity"]),
                    str(row["charging_speed"]),
                    str(row["rear_camera"]),
                ]),
                "description": row["description"],
            }
        )
    return pd.DataFrame(catalog_rows)


def build_interactions(phones: pd.DataFrame, reviews: pd.DataFrame, n_rows: int = 6500) -> pd.DataFrame:
    intents = ["product_discovery", "compare", "recommendation", "faq", "review_summary"]
    channels = ["web", "mobile", "app"]
    rows = []

    reviews_sample = reviews.sample(n=n_rows, replace=True, random_state=88).reset_index(drop=True)

    for i in range(n_rows):
        rv = reviews_sample.iloc[i]
        timestamp = datetime(2025, 1, 1) + timedelta(days=RNG.randint(0, 580), minutes=RNG.randint(0, 1400))
        rating = int(rv["rating"])
        sentiment = rv["sentiment"]

        if sentiment == "positive":
            converted = RNG.choices([1, 0], weights=[0.78, 0.22], k=1)[0]
        elif sentiment == "neutral":
            converted = RNG.choices([1, 0], weights=[0.52, 0.48], k=1)[0]
        else:
            converted = RNG.choices([1, 0], weights=[0.31, 0.69], k=1)[0]

        rows.append(
            {
                "interaction_id": f"I{i + 1:05d}",
                "customer_id": f"C{RNG.randint(100, 999)}",
                "product_id": int(rv["product_id"]),
                "intent": RNG.choices(intents, weights=[0.34, 0.2, 0.2, 0.14, 0.12], k=1)[0],
                "session_minutes": RNG.randint(3, 24),
                "rating_given": rating,
                "converted": converted,
                "channel": RNG.choice(channels),
                "timestamp": timestamp.isoformat(timespec="seconds"),
            }
        )

    return pd.DataFrame(rows)


def main() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    phones_rows = build_phone_rows()
    phones_df = pd.DataFrame(phones_rows)
    phones_df.to_csv(DATA_DIR / "smartphones.csv", index=False)

    reviews_df = build_reviews(phones_df, n_reviews=5600)
    reviews_df.to_csv(DATA_DIR / "customer_reviews.csv", index=False)

    faq_rows = build_faq_rows()
    faq_df = pd.DataFrame(faq_rows)
    faq_df.to_csv(DATA_DIR / "faq.csv", index=False)
    with (DATA_DIR / "faq.json").open("w", encoding="utf-8") as f:
        json.dump(
            [
                {"faq_id": row["faq_id"], "question": row["question"], "answer": row["answer"]}
                for row in faq_rows
            ],
            f,
            indent=2,
        )

    rules_df, rules_json = build_recommendation_rules(phones_df)
    rules_df.to_csv(DATA_DIR / "recommendation_rules.csv", index=False)
    with (DATA_DIR / "recommendation_rules.json").open("w", encoding="utf-8") as f:
        json.dump(rules_json, f, indent=2)

    app_catalog = build_catalog_for_app(phones_df)
    app_catalog.to_csv(DATA_DIR / "product_catalog.csv", index=False)

    interactions_df = build_interactions(phones_df, reviews_df, n_rows=6500)
    interactions_df.to_csv(DATA_DIR / "customer_interactions.csv", index=False)

    print(f"smartphones.csv rows: {len(phones_df)}")
    print(f"customer_reviews.csv rows: {len(reviews_df)}")
    print(f"faq.csv rows: {len(faq_df)}")
    print(f"recommendation_rules.csv rows: {len(rules_df)}")
    print(f"product_catalog.csv rows: {len(app_catalog)}")
    print(f"customer_interactions.csv rows: {len(interactions_df)}")


if __name__ == "__main__":
    main()
