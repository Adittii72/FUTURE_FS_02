#!/usr/bin/env python
"""Test API order"""
import requests

print("\n" + "="*70)
print("Testing API Order")
print("="*70 + "\n")

try:
    response = requests.get('http://localhost:8000/api/products/?category=accessories')
    data = response.json()
    
    print(f"Total items: {data.get('count', 0)}")
    print(f"\nFirst 5 products:")
    print("-" * 70)
    
    for idx, product in enumerate(data.get('results', [])[:5], 1):
        print(f"{idx}. {product['title']}")
        print(f"   Category: {product.get('sub_category', 'N/A')}")
        print(f"   Image: {product.get('primary_image', 'N/A')[:60]}...")
        print()
        
except Exception as e:
    print(f"Error: {e}")
