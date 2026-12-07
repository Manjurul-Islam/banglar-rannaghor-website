# coding: utf-8
"""Build /fridge.js, the data behind the "Cook with what you have" finder.

Source: tools/data/fridge-source/ holds the ingredient tags, swaps, meal types and cook times from the
original banglarrannaghor.com/fridge tool. Recipes it tagged keep those tags (after the same clean-ups the
old tool applied in the browser); recipes it never tagged are tagged here from their ingredient lists.
Each recipe's ingredients are stored as groups: one group per ingredient line, and any code in a group
satisfies it (e.g. "beef,mutton").
"""
import json
import re
from pathlib import Path

import sitedata

P = Path(__file__).resolve().parents[1]
SRC = P / 'tools' / 'data' / 'fridge-source'

GROUPS = [('p', 'Meat, eggs & dal', 'মাংস, ডিম ও ডাল', 'chicken'), ('f', 'Fish', 'মাছ', 'fish'),
          ('v', 'Vegetables & herbs', 'সবজি ও শাক', 'leaf'), ('d', 'Dairy', 'দুধ জাতীয়', 'milk'),
          ('g', 'Rice & flour', 'চাল ও আটা-ময়দা', 'wheat'), ('x', 'Cupboard', 'ভাঁড়ারের জিনিস', 'basket'),
          ('s', 'Spices', 'মসলা', 'chili')]
BASICS = ['onion', 'garlic', 'ginger', 'greenchili', 'rice']
MINOR = ['tomato', 'lemon', 'cilantro', 'mint', 'curryleaves', 'springonion']
# a swap only counts if the cook has what it calls for
NEEDS = {'rice': ['aromarice'], 'aromarice': ['rice'], 'beef': ['mutton'], 'mutton': ['beef'], 'butter': ['ghee'], 'ghee': ['butter'],
         'almond': ['cashew'], 'cashew': ['almond', 'cream'], 'atta': ['flour'], 'flour': ['atta'], 'mint': ['cilantro'], 'vinegar': ['lemon'],
         'lemon': ['vinegar'], 'tamarind': ['lemon'], 'milkpowder': ['cream', 'condensed'], 'cream': ['condensed', 'cashew'],
         'coconutmilk': ['coconut'], 'tomatopaste': ['tomato'], 'tomato': ['tomatopaste'], 'ketchup': ['tomatopaste'], 'besan': ['riceflour'],
         'riceflour': ['cornflour'], 'cornflour': ['riceflour'], 'mayo': ['yogurt'], 'milk': ['milkpowder', 'condensed'], 'yogurt': ['milk'],
         'cheese': [], 'mince': [], 'fish': [], 'paneer': [], 'greenchili': [], 'springonion': ['onion'], 'soysauce': [], 'capsicum': [],
         'breadcrumbs': [], 'coconut': [], 'chilisauce': ['ketchup'], 'condensed': ['milk']}

# English label (tidied), Bangla label, extra search words
ING = {
    'chicken': ('Chicken', 'মুরগি', 'murgi'), 'egg': ('Eggs', 'ডিম', 'dim deem'), 'dal': ('Dal', 'ডাল', 'lentils masoor musur moong mug chana chola booter chickpeas urad toor'),
    'mutton': ('Mutton / lamb', 'খাসি / ভেড়া', 'khasi goat lamb'), 'mince': ('Minced meat (keema)', 'কিমা', 'keema qeema mince'), 'beef': ('Beef', 'গরুর মাংস', 'gorur mangsho'),
    'paneer': ('Paneer', 'পনির', 'cottage cheese'),
    'fish': ('Other fish fillets (salmon, cod, basa)', 'অন্য মাছের ফিলে (স্যামন, কড, বাসা)', 'salmon cod basa tilapia fillet'),
    'shrimp': ('Shrimp / chingri', 'চিংড়ি', 'prawn chingri'), 'rui': ('Rui / carp fish', 'রুই / কাতলা', 'katla carp mach'), 'hilsa': ('Ilish (hilsa)', 'ইলিশ', 'ilish'),
    'shutki': ('Shutki (dried fish)', 'শুঁটকি', 'loitta chepa'), 'pabda': ('Pabda', 'পাবদা', ''), 'smallfish': ('Small fish (mola, kachki)', 'ছোট মাছ (মলা, কাচকি)', 'mola kachki puti'),
    'onion': ('Onion', 'পেঁয়াজ', 'peyaj'), 'garlic': ('Garlic', 'রসুন', 'roshun'), 'ginger': ('Ginger', 'আদা', 'ada'), 'greenchili': ('Green chilies', 'কাঁচা মরিচ', 'kacha morich'),
    'cilantro': ('Fresh coriander (dhonia pata)', 'ধনেপাতা', 'dhonia cilantro'), 'lemon': ('Lemon / lime', 'লেবু', 'lebu'), 'tomato': ('Tomato', 'টমেটো', ''),
    'potato': ('Potatoes', 'আলু', 'alu aloo'), 'carrot': ('Carrot', 'গাজর', 'gajor'), 'mint': ('Mint', 'পুদিনা', 'pudina'), 'capsicum': ('Bell pepper', 'ক্যাপসিকাম', 'capsicum'),
    'springonion': ('Spring onion', 'পেঁয়াজকলি', 'scallion'), 'peas': ('Green peas', 'মটরশুঁটি', 'motorshuti'), 'cabbage': ('Cabbage', 'বাঁধাকপি', 'badhakopi'),
    'cucumber': ('Cucumber', 'শসা', 'shosha'), 'eggplant': ('Eggplant (begun)', 'বেগুন', 'begun brinjal aubergine'), 'papaya': ('Green papaya', 'কাঁচা পেঁপে', 'pepe'),
    'curryleaves': ('Curry leaves', 'কারি পাতা', ''), 'cauliflower': ('Cauliflower', 'ফুলকপি', 'fulkopi'), 'beans': ('Green beans', 'শিম / বরবটি', 'shim borboti'),
    'gourd': ('Bottle gourd (lau)', 'লাউ', 'lau'), 'lettuce': ('Lettuce / celery', 'লেটুস / সেলেরি', ''), 'broccoli': ('Broccoli', 'ব্রকলি', ''),
    'spinach': ('Spinach / shaak', 'পালং / শাক', 'palong shak shaak'), 'mushroom': ('Mushrooms', 'মাশরুম', ''), 'mango': ('Mango', 'আম', 'aam'),
    'pumpkin': ('Pumpkin', 'মিষ্টিকুমড়া', 'kumra'), 'okra': ('Okra (dherosh)', 'ঢেঁড়স', 'dherosh bhindi'), 'corn': ('Corn', 'ভুট্টা', 'bhutta'),
    'yogurt': ('Yogurt (doi)', 'টক দই', 'doi dahi curd'), 'ghee': ('Ghee', 'ঘি', ''), 'milk': ('Milk', 'দুধ', 'dudh'), 'butter': ('Butter', 'মাখন', 'makhon'),
    'milkpowder': ('Milk powder', 'গুঁড়া দুধ', ''), 'cream': ('Cream / malai', 'ক্রিম / মালাই', 'malai'), 'cheese': ('Cheese', 'চিজ', 'mozzarella cheddar'),
    'condensed': ('Condensed / evaporated milk', 'কনডেন্সড মিল্ক', ''),
    'flour': ('Flour (maida)', 'ময়দা', 'maida'), 'rice': ('Rice (basmati / regular)', 'চাল (বাসমতি / সাধারণ)', 'chal basmati'), 'cornflour': ('Cornflour', 'কর্নফ্লাওয়ার', 'cornstarch'),
    'besan': ('Besan (gram flour)', 'বেসন', 'gram flour'), 'semolina': ('Semolina (suji)', 'সুজি', 'suji'), 'riceflour': ('Rice flour (chaler gura)', 'চালের গুঁড়া', ''),
    'aromarice': ('Chinigura / kalijeera rice', 'চিনিগুঁড়া / কালিজিরা চাল', 'polao rice'), 'bread': ('Bread', 'পাউরুটি', 'pauruti'),
    'breadcrumbs': ('Breadcrumbs', 'ব্রেডক্রাম্ব', ''), 'atta': ('Atta (whole wheat)', 'আটা', ''), 'noodles': ('Noodles', 'নুডলস', ''),
    'pasta': ('Pasta', 'পাস্তা', ''), 'semai': ('Semai (vermicelli)', 'সেমাই', 'vermicelli'), 'muri': ('Puffed rice (muri)', 'মুড়ি', ''),
    'mustardoil': ('Mustard oil', 'সরিষার তেল', 'shorisha'), 'vinegar': ('Vinegar', 'ভিনেগার', 'sirka'), 'cashew': ('Cashews', 'কাজুবাদাম', 'kaju'),
    'soysauce': ('Soy / oyster sauce', 'সয়া / অয়েস্টার সস', ''), 'kewra': ('Kewra / rose water', 'কেওড়া / গোলাপজল', ''), 'raisin': ('Raisins', 'কিশমিশ', 'kishmish'),
    'tomatopaste': ('Tomato paste', 'টমেটো পেস্ট', ''), 'chilisauce': ('Chili sauce', 'চিলি সস', ''), 'coconut': ('Coconut (fresh / grated)', 'নারকেল', 'narkel'),
    'almond': ('Almonds', 'কাঠবাদাম', ''), 'ketchup': ('Ketchup / tomato sauce', 'কেচাপ / টমেটো সস', ''), 'stock': ('Stock / broth', 'স্টক / ঝোল', 'broth'),
    'coconutmilk': ('Coconut milk', 'নারকেলের দুধ', ''), 'saffron': ('Saffron', 'জাফরান', 'jafran'), 'jaggery': ('Gur (jaggery)', 'গুড়', 'gur'),
    'pistachio': ('Pistachios', 'পেস্তাবাদাম', ''), 'tamarind': ('Tamarind (tetul)', 'তেঁতুল', 'tetul'), 'honey': ('Honey', 'মধু', 'modhu'),
    'mayo': ('Mayonnaise', 'মেয়োনিজ', ''), 'poppy': ('Poppy seeds (posto)', 'পোস্তদানা', 'posto'), 'peanut': ('Peanuts', 'চিনাবাদাম', 'badam'),
    'chocolate': ('Chocolate / cocoa', 'চকলেট / কোকো', ''),
    'chilipowder': ('Chili powder', 'মরিচ গুঁড়া', ''), 'cumin': ('Cumin', 'জিরা', 'jeera'), 'wholespice': ('Whole spices (bay leaf, cinnamon, cardamom, cloves)', 'গরম মসলা (তেজপাতা, দারুচিনি, এলাচ, লবঙ্গ)', ''),
    'corianderpowder': ('Coriander powder', 'ধনে গুঁড়া', ''), 'turmeric': ('Turmeric', 'হলুদ', 'holud'), 'blackpepper': ('Black pepper', 'গোলমরিচ', ''),
    'garammasala': ('Garam masala', 'গরম মসলা গুঁড়া', ''), 'fennel': ('Fennel, methi & other seeds', 'মৌরি, মেথি ও অন্য দানা', 'methi mouri'),
    'redchili': ('Dried red chilies', 'শুকনা মরিচ', ''), 'mustardseed': ('Mustard seeds / paste', 'সরিষা', 'shorisha'), 'panchphoron': ('Panch phoron', 'পাঁচফোড়ন', ''),
    'nigella': ('Kalonji (nigella)', 'কালোজিরা', 'kalojira'),
}

# Bangla for the swap advice: code -> (instead, works for)
SWAP_BN = {
    'greenchili': ('এক চিমটি চিলি ফ্লেক্স বা মরিচ গুঁড়া: ঝাল একই, তাজা ভাবটা একটু কম', 'বেশিরভাগ তরকারি ও ভর্তা'),
    'cilantro': ('বাদ দিন; স্বাদ একটু কম তাজা লাগবে', 'সাজানোর জন্য'),
    'yogurt': ('ঘন সাওয়ার ক্রিম, অথবা দুধে একটু লেবুর রস দিয়ে ৫ মিনিট রেখে দিন', 'ম্যারিনেড ও তরকারি। মিষ্টি দই বা রায়তার জন্য নয়'),
    'ghee': ('মাখন, এক মিনিট বেশি জ্বাল দিন যাতে পানি শুকিয়ে যায়', 'পোলাও, বিরিয়ানি, ডাল, হালুয়ার শেষে'),
    'lemon': ('ভিনেগার, অর্ধেক পরিমাণে', 'ম্যারিনেড ও রান্নার শেষে'),
    'flour': ('আটা, ফল একটু ভারী ও ঘরোয়া হবে', 'পরোটা, পুরি, কোটিং'),
    'milk': ('গুঁড়া দুধ পানিতে গুলে, অথবা ইভাপোরেটেড মিল্ক সমান পানিতে পাতলা করে', 'তরকারি, পায়েস, বিকেলের মিষ্টি'),
    'tomato': ('টিনের কুচানো টমেটো, অথবা প্রতি টমেটোর বদলে ১ টেবিল চামচ টমেটো পেস্ট', 'তরকারি ও মসলার বেস'),
    'rice': ('পোলাও আর তেহারিতে চিনিগুঁড়া বা কালিজিরা (ভেজানো চালের প্রতি কাপে প্রায় দেড় কাপ পানি); সাদা ভাতে যেকোনো লম্বা চাল। স্বাদ একটু আলাদা হতে পারে', 'বিরিয়ানি, পোলাও, সাদা ভাত'),
    'butter': ('ঘি, অথবা ঝাল রান্নায় সাধারণ তেল', 'তরকারি ও ভাজি। বেকিংয়ে নয়'),
    'mustardoil': ('সাধারণ তেল। সরিষার ঝাঁঝ থাকবে না, স্বাদ একটু নরম হবে', 'ভর্তা, আচার, কিছু তরকারি'),
    'cornflour': ('আলুর স্টার্চ, অথবা কোটিংয়ের জন্য চালের গুঁড়া', 'কোটিং ও ঘন করতে'),
    'vinegar': ('লেবু বা কাগজি লেবুর রস', 'চাইনিজ ধাঁচের রান্না, আচার, ম্যারিনেড'),
    'milkpowder': ('একটু ক্রিম বা ইভাপোরেটেড মিল্ক', 'রোস্ট, রেজালা ও যেসব তরকারিতে ঘনত্ব আনে'),
    'cashew': ('কাঠবাদাম, অথবা বাদ দিয়ে এক চামচ ক্রিম', 'কোরমা, রেজালা, বিরিয়ানির সাজ'),
    'soysauce': ('লাইট আর ডার্ক সয়া সস একটার বদলে আরেকটা চলে; ডার্ক একটু কম দিন', 'চাইনিজ ধাঁচের রান্না'),
    'kewra': ('বাদ দিন; সুগন্ধ একটু কম হবে', 'বিরিয়ানি, কাচ্চি, মিষ্টি'),
    'mint': ('ধনেপাতা', 'বিরিয়ানির স্তর, চাটনি'),
    'capsicum': ('যেকোনো রঙের ক্যাপসিকাম, অথবা বাদ দিন', 'চাইনিজ ধাঁচ ও ভাজি'),
    'raisin': ('বাদ দিন, অথবা এক চিমটি চিনি দিন', 'পোলাও, বিরিয়ানি, কাবসা'),
    'tomatopaste': ('বাড়তি একটা কুচানো টমেটো, একটু বেশি সময় কষিয়ে', 'তরকারি, কাবসা, পাস্তা'),
    'chilisauce': ('শ্রীরাচা বা যেকোনো ঝাল সস; অথবা কেচাপে চিলি ফ্লেক্স মিশিয়ে', 'চাইনিজ ধাঁচের রান্না'),
    'coconut': ('শুকনা নারকেল কোরা', 'চচ্চড়ি, পিঠার পুর, চাটনি'),
    'cream': ('ইভাপোরেটেড মিল্ক, অথবা কয়েকটা ভেজানো কাজু বেটে', 'কোরমা, রেজালা, মালাই তরকারি'),
    'almond': ('কাজুবাদাম', 'সাজানো, কোরমা'),
    'mince': ('মুরগির কিমা আর গরুর কিমা একটার বদলে আরেকটা চলে; রান্নার সময় বদলাবে', 'কিমা, সিঙ্গারা, কাটলেট'),
    'ketchup': ('টমেটো পেস্টে এক চিমটি চিনি আর একটু ভিনেগার', 'চাইনিজ ধাঁচের রান্না, নাশতা'),
    'mutton': ('গরুর মাংস; রান্নার সময় বদলাবে', 'তরকারি, কাচ্চি, রেজালা'),
    'springonion': ('পাতলা করে কাটা পেঁয়াজ, অথবা বাদ দিন', 'চাইনিজ ধাঁচের রান্না, সাজানো'),
    'besan': ('চালের গুঁড়ার সাথে একটু কর্নফ্লাওয়ার, মুচমুচে ব্যাটারের জন্য', 'শুধু পাকোড়া, বেগুনির ব্যাটার'),
    'riceflour': ('কর্নফ্লাওয়ার, শুধু মুচমুচে কোটিংয়ের জন্য। পিঠার বিকল্প নেই', 'কোটিং'),
    'condensed': ('দুধ চিনি দিয়ে জ্বাল দিয়ে প্রায় অর্ধেক করে ঘন করে', 'মিষ্টি'),
    'cheese': ('যেকোনো গলে যাওয়া চিজ: মোজারেলা আর চেডার একটার বদলে আরেকটা চলে', 'নাশতা, পাস্তা'),
    'stock': ('পানিতে একটা স্টক কিউব, অথবা শুধু পানি আর একটু বেশি লবণ', 'স্যুপ, কাবসা, পোলাও'),
    'aromarice': ('বাসমতি, ভেজানো চালের প্রতি কাপে ¼–½ কাপ বেশি পানি (হাঁড়িতে মাংসের রস বা দই থাকলে কম)। স্বাদ একটু আলাদা হবে', 'পোলাও, খিচুড়ি, তেহারি, পায়েস'),
    'coconutmilk': ('নারকেল কোরা গরম পানিতে ব্লেন্ড করে ছেঁকে', 'মালাই তরকারি, থাই ধাঁচের তরকারি'),
    'saffron': ('বাদ দিন', 'বিরিয়ানি, কাচ্চি, মিষ্টি'),
    'jaggery': ('ব্রাউন সুগার; স্বাদ একটু কম গভীর হবে', 'পিঠা, পায়েস'),
    'masoor': ('মুগ ডাল (একটু দেরিতে সেদ্ধ হয়)', 'রোজকার ডাল'),
    'beef': ('খাসির মাংস; রান্নার সময় বদলাবে', 'তরকারি, ভুনা'),
    'tamarind': ('লেবুর রসে এক চিমটি চিনি', 'চাটনি, চটপটি, ফুচকার পানি'),
    'breadcrumbs': ('গুঁড়া করা কর্নফ্লেক্স বা ক্র্যাকার', 'কাটলেট, ভাজার কোটিং'),
    'moong': ('মসুর ডাল (একটু তাড়াতাড়ি সেদ্ধ হয়)', 'রোজকার ডাল, খিচুড়ি'),
    'fish': ('যেকোনো শক্ত সাদা মাছ (তেলাপিয়া, বাসা, কড)', 'মাছের ঝোল ও ভাজা'),
    'atta': ('ময়দা, অথবা অর্ধেক ময়দা অর্ধেক আটা', 'রুটি, পরোটা'),
    'honey': ('চিনি, অথবা ম্যাপল সিরাপ', 'গ্লেজ, মিষ্টি'),
    'mayo': ('ঘন টক দই, এক চিমটি লবণ দিয়ে', 'ডিপ ও সালাদ'),
    'paneer': ('শক্ত টোফু, অথবা হালুমি', 'পনিরের তরকারি, চিলা'),
}

DALS = ['chickpeas', 'chanadal', 'masoor', 'moong', 'otherdal']
FISH = ['rui', 'pabda', 'hilsa', 'smallfish', 'shrimp', 'shutki', 'fish']


def clean(groups, title):
    """The old tool's browser-side fix-ups, done once at build time."""
    T = title.lower()
    gs = [list(dict.fromkeys('dal' if c in DALS else 'fish' if c == 'salmon' else c for c in g)) for g in groups]
    flat = {c for g in gs for c in g}
    if re.search(r'shutki|loitta|chepa', T) and 'shutki' not in flat: gs.append(['shutki'])
    elif re.search(r'\b(tuna|basa|cod|tilapia)\b', T) and not flat & set(FISH): gs.append(['fish'])
    pairs = [('beef', 'mutton')] + ([] if re.search(r'salmon|tuna', T) else [('rui', 'fish')])
    for g in gs:
        for a, b in pairs:
            if a in g and b not in g: g.append(b)
            elif b in g and a not in g: g.append(a)
    flat = {c for g in gs for c in g}
    if 'mince' not in flat and re.search(r'keema|qeema|kima|mince|seekh|shami|chapli|nargisi', T) and not re.search(r'aloo|potato|chicken|fish|tuna|veg|egg kabab', T):
        gs.append(['mince'])
    if not flat & {'chicken', 'beef', 'mutton', 'mince', 'fish', 'egg', 'paneer'} and re.search(r'reshmi|boti|tikka', T): gs.append(['chicken'])
    if re.search(r'fish|paneer|palak|shrimp|prawn', T): gs = [g for g in gs if 'mince' not in g]
    mi = next((i for i, g in enumerate(gs) if 'mince' in g), -1)
    if mi >= 0:
        meats = {'beef', 'mutton', 'chicken'}
        found = [i for i, g in enumerate(gs) if i != mi and set(g) & meats]
        for i in found:
            for c in gs[i]:
                if c not in gs[mi]: gs[mi].append(c)
        gs = [g for i, g in enumerate(gs) if i not in found]
    out, seen = [], set()
    for g in gs:
        k = ','.join(g)
        if g and k not in seen: seen.add(k); out.append(k)
    return '|'.join(out)


# keyword rules for tagging recipes the old tool never saw (matched per ingredient line)
RX = {
    'chicken': r'chicken|murgi', 'egg': r'\beggs?\b', 'dal': r'\bdal\b|lentil|chickpea|chola|booter|masoor|moong|\bmug\b', 'mutton': r'mutton|lamb|goat|khasi',
    'mince': r'\bmince\b|(minced|ground) (beef|meat|chicken|mutton|lamb)|keema|qeema', 'beef': r'\bbeef\b', 'paneer': r'paneer', 'shrimp': r'shrimp|prawn|chingri', 'hilsa': r'hilsa|ilish',
    'rui': r'\brui\b|rohu|katla|carp', 'pabda': r'pabda', 'shutki': r'shutki|dried fish|loitta', 'smallfish': r'\bmola\b|kachki|puti',
    'fish': r'\bfish\b|salmon|tilapia|\bbasa\b|\bcod\b|tuna|pomfret|rupchanda|koral', 'onion': r'onion|peyaj', 'garlic': r'garlic', 'ginger': r'ginger',
    'greenchili': r'green chil', 'cilantro': r'coriander leaves|cilantro|dhonia', 'lemon': r'lemon|lime', 'tomato': r'tomato(?!.*(paste|ketchup|sauce))',
    'potato': r'potato|\balu\b|aloo', 'carrot': r'carrot', 'mint': r'\bmint\b', 'capsicum': r'capsicum|bell pepper', 'springonion': r'spring onion|scallion',
    'peas': r'\bpeas\b', 'cabbage': r'cabbage', 'cucumber': r'cucumber', 'eggplant': r'eggplant|brinjal|begun|aubergine', 'papaya': r'papaya',
    'curryleaves': r'curry lea', 'cauliflower': r'cauliflower', 'beans': r'green beans|\bbeans\b', 'gourd': r'gourd|\blau\b', 'spinach': r'spinach|palong|\bshaa?k\b',
    'mushroom': r'mushroom', 'mango': r'\bmango', 'pumpkin': r'pumpkin', 'okra': r'okra|dherosh', 'corn': r'\bcorn\b(?! ?(flour|starch))|sweet ?corn', 'broccoli': r'broccoli',
    'yogurt': r'yogh?urt|\bdoi\b|curd', 'ghee': r'\bghee\b', 'milk': r'\bmilk\b(?! powder)', 'butter': r'butter', 'milkpowder': r'milk powder|powdered milk',
    'cream': r'\bcream\b|malai', 'cheese': r'cheese', 'condensed': r'condensed|evaporated', 'flour': r'all-purpose|maida|(?<!corn )(?<!rice )(?<!gram )(?<!chickpea )\bflour\b',
    'rice': r'\brice\b(?! ?(flour|vinegar|paper|wine|noodle))|basmati', 'aromarice': r'chinigura|kalijeera|kalijira', 'cornflour': r'corn ?flour|corn ?starch', 'besan': r'besan|gram flour|chickpea flour',
    'semolina': r'semolina|suji|sooji', 'riceflour': r'rice flour|chaler gura', 'bread': r'\bbread\b(?! ?crumb)', 'breadcrumbs': r'bread ?crumb|panko',
    'atta': r'\batta\b|whole wheat', 'noodles': r'noodle', 'pasta': r'pasta|spaghetti|macaroni', 'semai': r'semai|vermicelli', 'muri': r'puffed rice|\bmuri\b',
    'mustardoil': r'mustard oil', 'vinegar': r'vinegar', 'cashew': r'cashew', 'soysauce': r'soy sauce|oyster sauce', 'kewra': r'kewra|rose ?water',
    'raisin': r'raisin|kishmish', 'tomatopaste': r'tomato paste|tomato puree', 'chilisauce': r'chil+i sauce|sriracha|hot sauce', 'coconut': r'coconut(?! milk)',
    'almond': r'almond', 'ketchup': r'ketchup|tomato sauce', 'stock': r'stock|broth', 'coconutmilk': r'coconut milk', 'saffron': r'saffron',
    'jaggery': r'jaggery|\bgur\b', 'pistachio': r'pistachio', 'tamarind': r'tamarind|tetul', 'honey': r'honey', 'mayo': r'mayo', 'poppy': r'poppy|posto',
    'peanut': r'peanut', 'chocolate': r'chocolate|cocoa', 'chilipowder': r'chil+i powder|red chil+i powder|cayenne|paprika', 'cumin': r'cumin|jeera',
    'wholespice': r'bay lea|cinnamon|cardamom|clove', 'corianderpowder': r'coriander powder|ground coriander', 'turmeric': r'turmeric|holud',
    'blackpepper': r'black pepper|pepper powder', 'garammasala': r'garam masala', 'fennel': r'fennel|methi|fenugreek|mouri',
    'redchili': r'dried red chil|dry red chil|whole red chil', 'mustardseed': r'mustard seed|mustard paste', 'panchphoron': r'panch ?phoron|five[- ]spice',
    'nigella': r'nigella|kalonji|kalojira',
}


def autotag(r):
    groups = []
    for line in r['d'].get('ingredients', []):
        t = line.lower()
        if re.match(r'\s*(salt|sugar|water|oil|vegetable oil)\b', t) and 'mustard' not in t: continue
        hits = [c for c, rx in RX.items() if re.search(rx, t)]
        if hits: groups.append(hits)
    return clean(groups, r['title'])


def guess_meal(t):
    T = t.lower()
    if re.search(r'pitha|payesh|halwa|chom ?chom|mishti|cake|kheer|firni|shemai|semai|rasmalai|ras malai|laddu|jilapi|pudding|sweet|dessert|kulfi|custard|sandesh|rosogolla|roshogolla|falooda|sondesh', T): return 'E'
    if re.search(r'kabab|kebab|chaat|momo|patties|patty|\bpuri\b|salad|pakora|singara|samosa|\broll|cutlet|\bchop\b|beguni|fuchka|chotpoti|taco|starter|wings|toast|sandwich|majestic|fries|nugget|bhaji|chow mein|noodle|ramen|maggi', T): return 'S'
    if re.search(r'morning|sokaler|breakfast|porota|paratha|bhurji|bhujri', T): return 'B'
    return 'LD'


def minutes(s):
    if not s: return 0
    h = re.search(r'(\d+(?:\.\d+)?)\s*h', s); m = re.search(r'(\d+)\s*m', s)
    return int(float(h.group(1)) * 60 if h else 0) + int(m.group(1) if m else 0)


def build():
    recipes, _ = sitedata.load()
    src = json.loads((SRC / 'data.json').read_text())
    meals = json.loads((SRC / 'meals.json').read_text())
    times = json.loads((SRC / 'times.json').read_text())
    tagged = {r[0]: r for r in src['r']}
    pop = {}
    for c, v in src['i'].items():
        k = 'dal' if c in DALS else 'fish' if c == 'salmon' else c
        pop[k] = pop.get(k, 0) + v[2]
    group_of = {c: v[1] for c, v in src['i'].items()}
    group_of.update({c: 'f' for c in FISH}, dal='p')
    ing = {}
    for c, (en, bn, extra) in ING.items():
        ing[c] = [en, bn, group_of.get(c, 'x'), pop.get(c, 0), extra]
    out, auto = [], 0
    for r in recipes:
        if r['slug'] in tagged:
            g = clean([x.split(',') for x in tagged[r['slug']][5].split('|')], r['title'])
        else:
            g = autotag(r); auto += 1
        g = '|'.join(x for x in g.split('|') if all(c in ing for c in x.split(',')))
        if not g: continue
        t = times.get(r['slug'], [0, 0])
        out.append([r['id'], g, meals.get(r['slug']) or guess_meal(r['title']), t[0] or minutes(r['time'])])
    swaps = {c: [v[0], SWAP_BN[c][0], v[1], SWAP_BN[c][1]] for c, v in src['s'].items() if c in SWAP_BN and c not in ('chickpeas', 'chanadal', 'otherdal', 'salmon')}
    data = {'groups': GROUPS, 'basics': BASICS, 'minor': MINOR, 'needs': NEEDS, 'ing': ing, 'swaps': swaps, 'recipes': out}
    (P / 'fridge.js').write_text('window.BR_FRIDGE = ' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n', encoding='utf-8')
    return len(out), auto, len(swaps)


if __name__ == '__main__':
    print('fridge: %d recipes (%d auto-tagged), %d swaps' % build())
