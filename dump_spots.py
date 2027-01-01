import sys
import catalog_data
sys.stdout.reconfigure(encoding='utf-8')

for s in catalog_data.CATALOG:
    price_tag = "FREE" if s['price_aed'] == 0 else f"{s['price_aed']} AED"
    print(f"{s['id']}. **{s['name']}** ({s['emirate']}) — *{s['category']}* · `{price_tag}`")
