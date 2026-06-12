import json
from duckduckgo_search import DDGS
import time
import os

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

ddgs = DDGS()

for category, items in menu_data.items():
    for item in items:
        name = item['name']
        query = f"{name} Sri Lanka food high quality" if 'kottu' in name.lower() or 'deviled' in name.lower() else f"{name} high quality food photography"
        print(f"Fetching image for {name} with query: {query}")
        try:
            results = ddgs.images(query, max_results=1)
            if results:
                item['image_url'] = results[0]['image']
            else:
                item['image_url'] = 'https://images.unsplash.com/photo-1546069901-ba9599a7e63c?w=800&auto=format&fit=crop' # default food
        except Exception as e:
            print(f"Error for {name}: {e}")
            item['image_url'] = 'https://images.unsplash.com/photo-1546069901-ba9599a7e63c?w=800&auto=format&fit=crop'
        time.sleep(1) # Be nice to the API

formatted_menu_data = "MENU_DATA = " + json.dumps(menu_data, indent=4)
new_app_code = app_code[:start] + formatted_menu_data + app_code[end:]

with open(app_path, 'w', encoding='utf-8') as f:
    f.write(new_app_code)

print("Successfully updated app.py with image URLs")
