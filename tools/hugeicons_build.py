"""Build tools/data/hugeicons.json from the Hugeicons free package (MIT, (c) 2025 Hugeicons, https://hugeicons.com).

Usage: python3 tools/hugeicons_build.py <path to @hugeicons/core-free-icons package dir>
Each site icon name maps to one Hugeicons glyph chosen for its context. Stroke colour and width are
stripped from the paths so the site's .icon CSS controls them; fills are kept.
"""
import json
import re
import sys
from pathlib import Path

ICONS = {
    # navigation and UI
    'arrow': 'ArrowRight02Icon', 'back': 'ArrowLeft02Icon', 'down': 'ArrowDown02Icon', 'up': 'ArrowUp02Icon',
    'chev': 'ArrowDown01Icon', 'search': 'Search01Icon', 'save': 'Bookmark02Icon', 'menu': 'Menu01Icon',
    'close': 'Cancel01Icon', 'user': 'UserCircleIcon', 'globe': 'LanguageSkillIcon', 'logout': 'LogoutSquare01Icon',
    'key': 'Key01Icon', 'mail': 'Mail01Icon', 'check': 'Tick02Icon', 'print': 'PrinterIcon', 'play': 'PlayIcon',
    'star': 'StarIcon', 'heart': 'FavouriteIcon', 'clock': 'Clock01Icon', 'pin': 'Location01Icon',
    'youtube': 'YoutubeIcon', 'instagram': 'InstagramIcon',
    'lock': 'LockKeyholeIcon', 'checkcircle': 'CheckmarkCircle02Icon', 'facebook': 'Facebook01Icon', 'whatsapp': 'WhatsappIcon', 'pinterest': 'PinterestIcon',
    # sections and actions
    'cookbook': 'CookBookIcon',       # Recipes nav
    'pot': 'CookingPotIcon',          # Bangladeshi kitchen nav, dinner
    'book': 'BookOpen01Icon',         # Kitchen guides nav
    'serves': 'ServingFoodIcon',      # servings, "our picks", dish lands here
    'basket': 'ShoppingBasket01Icon', # ingredients
    'steps': 'LeftToRightListNumberIcon',  # method steps
    'flame': 'FireIcon',              # family recipes, cook this tonight, breakfast
    'spoon': 'SpoonIcon',             # recipe help
    'crack': 'HammerIcon',            # Crack the handi button
    'leaf': 'Leaf01Icon',
    'chili': 'PepperIcon',            # marquee separators
    'bowl': 'Dish01Icon',             # photo-less recipe card
    'tea': 'TeaIcon',                 # tea-time meal
    # fridge finder
    'fridge': 'FridgeIcon', 'swap': 'ArrowDataTransferHorizontalIcon', 'share': 'Share08Icon', 'cart': 'ShoppingCart01Icon',
    'timer': 'Timer02Icon', 'milk': 'MilkBottleIcon', 'wheat': 'WheatIcon', 'idea': 'Idea01Icon', 'refresh': 'Refresh01Icon',
    'sparkle': 'SparklesIcon', 'link': 'Link01Icon', 'sort': 'Sorting05Icon',
    # food categories
    'rice': 'RiceBowl01Icon', 'fish': 'FishFoodIcon', 'chicken': 'ChickenThighsIcon', 'steak': 'SteakIcon',
    'dal': 'SoupIcon', 'egg': 'EggsIcon', 'snack': 'FrenchFries02Icon', 'bread': 'Bread01Icon', 'sweet': 'CakeSliceIcon',
}

ATTR = re.compile(r'(\w+):\s*"([^"]*)"')
DROP = {'key', 'stroke', 'strokeWidth', 'strokeLinecap', 'strokeLinejoin'}


def kebab(k):
    return re.sub(r'([A-Z])', lambda m: '-' + m.group(1).lower(), k)


def convert(src):
    out = []
    for tag, attrs in re.findall(r'\[\s*"(\w+)",\s*\{([^}]*)\}\s*\]', src):
        kv = [(kebab(k), v) for k, v in ATTR.findall(attrs) if k not in DROP or (k == 'strokeWidth' and v != '1.5')]
        out.append(f'<{tag} ' + ' '.join(f'{k}="{v}"' for k, v in kv) + '/>')
    return ''.join(out)


def main(pkg):
    esm = Path(pkg) / 'dist' / 'esm'
    data = {name: convert((esm / f'{glyph}.js').read_text()) for name, glyph in ICONS.items()}
    out = Path(__file__).parent / 'data' / 'hugeicons.json'
    out.write_text(json.dumps({'source': 'Hugeicons Free 4.4.0, MIT License, (c) 2025 Hugeicons, https://hugeicons.com',
                               'glyphs': ICONS, 'icons': data}, indent=1), encoding='utf-8')
    print(f'{len(data)} icons -> {out}')


if __name__ == '__main__':
    main(sys.argv[1])
