#!/usr/bin/env python3
"""
Demonstration script for the bicycle generator.

This script shows how to use the bicycle generator module to generate
all possible bicycle modifications from an Excel specification file.
"""

import os
import json
from bicycle_generator import generate_bicycles


def main():
    """Demonstrate the bicycle generator functionality."""
    print("Bicycle Generator Demo")
    print("=" * 50)
    
    # Get the path to the Excel file
    excel_path = os.path.join(os.path.dirname(__file__), 'Bicycle.xlsx')
    
    if not os.path.exists(excel_path):
        print(f"Error: Excel file not found at {excel_path}")
        return
    
    print(f"Reading bicycle specifications from: {excel_path}")
    print()
    
    try:
        # Generate bicycles
        print("Generating all possible bicycle modifications...")
        result_json = generate_bicycles(excel_path)
        
        # Parse the JSON result
        bicycles = json.loads(result_json)
        
        print(f"✓ Successfully generated {len(bicycles)} bicycle modifications")
        print()
        
        print("Example bicycles:")
        print("-" * 30)
        
        target_ids = ["CITY-R26SSH1-01", "CITY-D27MSH3C08"]
        
        for target_id in target_ids:
            for bicycle in bicycles:
                if bicycle['ID'] == target_id:
                    print(f"Bicycle ID: {bicycle['ID']}")
                    print(f"  Manufacturer: {bicycle['Manufacturer']}")
                    print(f"  Type: {bicycle['Type']}")
                    print(f"  Frame: {bicycle['Frame type']} ({bicycle['Frame material']})")
                    print(f"  Brakes: {bicycle['Brake type']}")
                    print(f"  Wheels: {bicycle['Wheel diameter']}")
                    print(f"  Groupset: {bicycle['Groupset manufacturer']} {bicycle['Groupset name']}")
                    print(f"  Color: {bicycle['Frame color']}")
                    print(f"  Suspension: {bicycle['Has suspension']}")
                    if bicycle['Has suspension'] == 'TRUE':
                        print(f"  Suspension travel: {bicycle['Suspension travel']}")
                    print()
                    break
        
        # Show some statistics
        print("Statistics:")
        print("-" * 30)
        
        # Count by brake type
        brake_types = {}
        for bicycle in bicycles:
            brake_type = bicycle['Brake type']
            brake_types[brake_type] = brake_types.get(brake_type, 0) + 1
        
        print("Brake types:")
        for brake_type, count in brake_types.items():
            print(f"  {brake_type}: {count} bicycles")
        
        # Count by wheel diameter
        wheel_sizes = {}
        for bicycle in bicycles:
            wheel_size = bicycle['Wheel diameter']
            wheel_sizes[wheel_size] = wheel_sizes.get(wheel_size, 0) + 1
        
        print("\nWheel sizes:")
        for wheel_size, count in wheel_sizes.items():
            print(f"  {wheel_size}: {count} bicycles")
        
        # Count by suspension
        suspension_types = {}
        for bicycle in bicycles:
            has_suspension = bicycle['Has suspension']
            suspension_types[has_suspension] = suspension_types.get(has_suspension, 0) + 1
        
        print("\nSuspension:")
        for suspension_type, count in suspension_types.items():
            print(f"  {suspension_type}: {count} bicycles")
        
        print()
        print("✓ Demo completed successfully!")
        
        # Optionally save to file
        output_file = 'generated_bicycles.json'
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(result_json)
        print(f"✓ Full bicycle data saved to: {output_file}")
        
    except Exception as e:
        print(f"Error: {str(e)}")


if __name__ == '__main__':
    main()
