import os

def load_inventory_data(filepath):
    # Intentional Smell 1: Manual file read and splitting instead of using csv module
    if not os.path.exists(filepath):
        print(f"Error: {filepath} not found.")
        return []
    
    file = open(filepath, 'r')
    lines = file.readlines()
    file.close()
    
    products = []
    # Skip header line
    for line in lines[1:]:
        row = line.strip().split(',')
        if not row or len(row) < 6:
            continue
        # Intentional Smell 2: Fragile manual tuple construction with index access
        sku = row[0]
        name = row[1]
        category = row[2]
        quantity = int(row[3])
        price = float(row[4])
        reorder_level = int(row[5])
        products.append((sku, name, category, quantity, price, reorder_level))
        
    return products

def generate_report(products):
    print("========================================")
    print("      INVENTORY STATUS REPORT           ")
    print("========================================")
    
    # Calculate global metrics
    total_items = 0
    total_val = 0.0
    
    for p in products:
        # Tuple index access makes it harder to read
        total_items += p[3]
        total_val += p[3] * p[4]
        
    print(f"Total Unique Items: {len(products)}")
    print(f"Total Inventory Qty: {total_items}")
    print(f"Total Portfolio Value: ${total_val:,.2f}")
    print("----------------------------------------")
    
    # Group totals by category
    # Intentional Smell 3: Manual dict checks instead of using collections.defaultdict
    category_totals = {}
    for p in products:
        cat = p[2]
        val = p[3] * p[4]
        if cat not in category_totals:
            category_totals[cat] = 0.0
        category_totals[cat] = category_totals[cat] + val
        
    print("Portfolio Value by Category:")
    # Intentional Smell 4: Looping over keys only, not utilizing dict.items()
    for cat in category_totals:
        val = category_totals[cat]
        print(f"  - {cat}: ${val:,.2f}")
    print("----------------------------------------")
    
    # Intentional Smell 5: Mutation via in-place .sort() on original list
    products.sort(key=lambda p: p[0])
    
    print("Detailed Inventory (Sorted by SKU):")
    for p in products:
        status = "OK"
        if p[3] <= p[5]:
            status = "REORDER"
        print(f"  * [{p[0]}] {p[1]:<20} | Cat: {p[2]:<10} | Qty: {p[3]:>3} | Price: ${p[4]:>5.2f} | Status: {status}")
    print("----------------------------------------")
    
    # Intentional Smell 6: Verbose multi-step control loop for filtering low-stock items
    low_stock_items = []
    for p in products:
        qty = p[3]
        reorder = p[5]
        if qty <= reorder:
            low_stock_items.append(p)
            
    print(f"Low Stock Alerts ({len(low_stock_items)} items):")
    for p in low_stock_items:
        print(f"  ALERT: {p[1]} (SKU: {p[0]}) is low on stock! Qty: {p[3]} (Reorder Level: {p[5]})")
    print("========================================")

if __name__ == "__main__":
    filepath = "sample_inventory.csv"
    products = load_inventory_data(filepath)
    if products:
        generate_report(products)
