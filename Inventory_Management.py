# -*- coding: utf-8 -*-
"""
Created on Sat Jun  7 17:57:33 2025

@author: Masego
"""

class Product:  # Product class to represent items in inventory
    def __init__(self, name, price, quantity, category):
        self.name = name  # Product name
        self.price = price  # Product price
        self.quantity = quantity  # Available quantity
        self.category = category  # Product category

    def __str__(self):  # String representation of product
        return f'{self.name}: R{self.price:.2f} (Quantity: {self.quantity}, Category: {self.category})'


class Inventory:  # Inventory class to manage products
    def __init__(self):  # Initialize empty product list
        self.products = []  # List to store products
    
    def add_product(self, product):  # Add a product to inventory
        self.products.append(product)  # Append product to list
    
    def update_product(self, name, price=None, quantity=None):  # Update product details
        for product in self.products:  # Search through products
            if product.name == name:  # Check for matching name
                if price is not None:  # Update price if provided
                    product.price = price
                if quantity is not None:
                    product.quantity = quantity
                return True  # Return True if updated
        print(f"Error: '{name}' not found in inventory 🚫")
        return False  # Return False if product not found

    def display_products(self):  # Display all products
        if not self.products:  # Check if inventory is empty
            print('No products in inventory.')
            return
        
        print("\n🛒 Current Inventory:")
        print("-" * 40)
        for product in self.products:
            print(product)
        print("-" * 40)
    
    def find_product(self, name):  # Find product by name
        try:
            product = next((p for p in self.products if p.name == name), None)
            if product:
                return product
            else:
                raise ValueError(f"Error: '{name}' not found 🚫")
        except ValueError as e:
            print(e)
            return None

    def total_inventory_value(self):  # Calculate total inventory value
        total = sum(p.price * p.quantity for p in self.products)  # Calculate total value
        return total  # Return calculated total
    
    def check_low_stock(self, threshold=3):  # Flag low-stock items
        low_stock_items = [p for p in self.products if p.quantity < threshold]
        if low_stock_items:
            print("⚠️ Low Stock Warning!")
            for item in low_stock_items:
                print(item)
        else:
            print("✅ All stock levels are healthy.")

# Test the code
if __name__ == "__main__":
    inv = Inventory()  # Create new inventory
    inv.add_product(Product("Laptop", 15000, 5, "Electronics"))  # Add product
    inv.add_product(Product("Mouse", 200, 2, "Accessories"))  # Add product
    inv.add_product(Product("Notebook", 50, 10, "Stationery")) # Add product
    inv.add_product(Product("Headphones", 800, 1, "Accessories")) # Add product
    inv.display_products()  # Show all products
    inv.check_low_stock()  # Check stock levels
    print("\n🔍 Searching for 'Mouse':") # Use find_product
    found = inv.find_product("Mouse")
    if found:
        print("Found:", found)
    print("\n🔧 Updating 'Headphones':") # Use update_product
    updated = inv.update_product("Headphones", price=850, quantity=3)
    if updated:
        print("Updated successfully!")

   
    inv.display_products()  # Show updated inventory
