import json

product = {}

# read product data from keyboard
product['name'] = input('Product name: ').strip()
product['price'] = round(float(input('Product price: ')), 2)

paid_input = input('Paid (yes/no): ').strip().lower()
product['paid'] = paid_input == 'yes'

# save product data to json file
with open('product.json', 'w', encoding='utf-8') as file:
  json.dump(product, file, indent=4, ensure_ascii=False)
