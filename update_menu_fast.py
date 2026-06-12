import json
import os
import urllib.parse

app_path = os.path.join(os.path.dirname(__file__), 'app.py')

with open(app_path, 'r', encoding='utf-8') as f:
    app_code = f.read()

start = app_code.find('MENU_DATA = {')
end = app_code.find('\n\n@app.route')

if start == -1 or end == -1:
    print("Could not find MENU_DATA block")
    exit(1)

menu_data_str = app_code[start:end]
exec_globals = {}
exec(menu_data_str, exec_globals)
menu_data = exec_globals['MENU_DATA']

for category, items in menu_data.items():
    for item in items:
        name = item['name']
        name_lower = name.lower()
        
        # Determine specific tags based on the item's name to ensure food-specificity and uniqueness
        name_clean = name_lower.replace(' / ', ',').replace(' & ', ',').replace(' and ', ',').replace(' (v)', '')
        words = [w.strip() for w in name_clean.split() if w.strip()]
        
        # Base category identifier to guarantee cooked food/beverages instead of live animals
        if 'pizza' in name_lower:
            tags = ['pizza', 'food']
        elif 'kottu' in name_lower:
            tags = ['kottu', 'streetfood']
        elif 'nasi goreng' in name_lower:
            tags = ['nasigoreng', 'dish']
        elif 'fried rice' in name_lower:
            tags = ['friedrice', 'dish']
        elif 'noodles' in name_lower:
            tags = ['noodles', 'dish']
        elif 'briyani' in name_lower or 'biryani' in name_lower:
            tags = ['biryani', 'dish']
        elif 'naan' in name_lower:
            tags = ['naan', 'flatbread']
        elif 'masala' in name_lower or 'kurma' in name_lower or 'curry' in name_lower or 'chettinad' in name_lower:
            tags = ['curry', 'dish']
        elif 'soup' in name_lower:
            tags = ['soup', 'cooked']
        elif 'salad' in name_lower:
            tags = ['salad', 'plate']
        elif 'omelette' in name_lower:
            tags = ['omelette', 'cooked']
        elif 'tandoori' in name_lower:
            tags = ['tandoori', 'cooked']
        elif 'juice' in name_lower or 'shake' in name_lower or 'faloda' in name_lower or 'tea' in name_lower or 'cafe' in name_lower or 'beverage' in name_lower:
            tags = ['drink', 'beverage']
        elif 'cake' in name_lower or 'cream' in name_lower or 'brownie' in name_lower or 'dessert' in name_lower:
            tags = ['dessert', 'sweet']
        else:
            tags = ['food', 'cooked']
            
        # Add descriptive terms from the name
        for word in words:
            if word not in ['pizza', 'house', 'and', 'with', 'for', 'fried', 'rice', 'nasi', 'goreng', 'local', 'favorites', 'soups', 'sides', 'drinks', 'desserts', 'special'] and word not in tags:
                tags.append(word)
                
        # Limit to 3 tags max to keep queries clean on loremflickr
        tag_str = ','.join(tags[:3])
        
        # We append a specific item id to avoid browser caching the same image for all
        item['image_url'] = f"https://loremflickr.com/400/300/{tag_str}?lock={item['id']}"

formatted_menu_data = "MENU_DATA = " + json.dumps(menu_data, indent=4)
new_app_code = app_code[:start] + formatted_menu_data + app_code[end:]

with open(app_path, 'w', encoding='utf-8') as f:
    f.write(new_app_code)

print("Successfully updated app.py with fast image URLs")
