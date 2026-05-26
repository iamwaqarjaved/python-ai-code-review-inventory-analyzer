import os
import csv
from collections import defaultdict

def load_inventory_data(filepath):
    # Accepted Suggestion: Use standard library context managers and csv.DictReader
    if not os.path.exists(filepath):
        print(f"Error: {filepath} not found.")
        return []
    
    products = []
    with open(filepath, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            products.append({
                'sku': row['sku'],
                'name': row['name'],
                'category': row['category'],
                'quantity': int(row['quantity']),
                'price': float(row['price']),
                'reorder_level': int(row['reorder_level'])
            })
    return products

def generate_report(products):
    print("========================================")
    print("      INVENTORY STATUS REPORT           ")
    print("========================================")
    
    # Calculate global metrics
    total_items = 0
    total_val = 0.0
    
    for p in products:
        total_items += p['quantity']
        total_val += p['quantity'] * p['price']
        
    print(f"Total Unique Items: {len(products)}")
    print(f"Total Inventory Qty: {total_items}")
    print(f"Total Portfolio Value: ${total_val:,.2f}")
    print("----------------------------------------")
    
    # Group totals by category
    # Accepted Suggestion: Use collections.defaultdict for grouping category totals
    category_totals = defaultdict(float)
    for p in products:
        category_totals[p['category']] += p['quantity'] * p['price']
        
    print("Portfolio Value by Category:")
    # Accepted Suggestion: Use dict.items() when iterating and printing category summaries
    for cat, val in category_totals.items():
        print(f"  - {cat}: ${val:,.2f}")
    print("----------------------------------------")
    
    # Accepted Suggestion: Use sorted() to print sorted data without mutating original list
    sorted_products = sorted(products, key=lambda p: p['sku'])
    
    print("Detailed Inventory (Sorted by SKU):")
    for p in sorted_products:
        status = "OK"
        if p['quantity'] <= p['reorder_level']:
            status = "REORDER"
        print(f"  * [{p['sku']}] {p['name']:<20} | Cat: {p['category']:<10} | Qty: {p['quantity']:>3} | Price: ${p['price']:>5.2f} | Status: {status}")
    print("----------------------------------------")
    
    # Rejected Suggestion Defense: We keep the readable loop for clarity and maintenance
    # To maintain 100% output equivalence to the mutated original analyzer,
    # we filter and iterate based on the sku-sorted list representation.
    low_stock_items = []
    for p in sorted_products:
        if p['quantity'] <= p['reorder_level']:
            low_stock_items.append(p)
            
    print(f"Low Stock Alerts ({len(low_stock_items)} items):")
    for p in low_stock_items:
        print(f"  ALERT: {p['name']} (SKU: {p['sku']}) is low on stock! Qty: {p['quantity']} (Reorder Level: {p['reorder_level']})")
    print("========================================")

if __name__ == "__main__":
    filepath = "sample_inventory.csv"
    products = load_inventory_data(filepath)
    if products:
        generate_report(products)
