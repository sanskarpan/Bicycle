"""
Bicycle Generator Module

This module reads an Excel file containing bicycle specifications and generates
all possible bicycle modifications as a JSON document.
"""

import pandas as pd
import json
import itertools
from typing import Dict, List, Any


def generate_bicycles(excel_file_path: str) -> str:
    """
    Generate all possible bicycle modifications from an Excel specification file.
    
    Args:
        excel_file_path (str): Absolute path to the Excel file (.xlsx)
        
    Returns:
        str: JSON string containing all possible bicycle modifications
    """
    try:
        # Read the Excel file
        xl = pd.ExcelFile(excel_file_path)
        
        # Parse the ID sheet to get all designator combinations
        id_df = pd.read_excel(excel_file_path, sheet_name='ID')
        
        # Get designator names (column headers) and their possible values
        designators = {}
        for col in id_df.columns:
            # Get non-null values for each designator
            values = id_df[col].dropna().tolist()
            if values:  # Only include designators that have values
                designators[col] = values
        
        # Parse GENERAL sheet for common fields
        general_df = pd.read_excel(excel_file_path, sheet_name='GENERAL')
        general_fields = general_df.iloc[0].to_dict()
        
        # Parse other sheets for designator-specific fields
        designator_fields = {}
        for sheet_name in xl.sheet_names:
            if sheet_name not in ['ID', 'GENERAL']:
                sheet_df = pd.read_excel(excel_file_path, sheet_name=sheet_name)
                
                # First column contains designator values
                designator_col = sheet_df.columns[0]
                
                # Create mapping of designator value to fields
                for _, row in sheet_df.iterrows():
                    designator_value = row[designator_col]
                    fields = {}
                    for col in sheet_df.columns[1:]:  # Skip first column (designator)
                        fields[col] = row[col]
                    
                    # Store the mapping using designator name and value
                    if designator_col not in designator_fields:
                        designator_fields[designator_col] = {}
                    designator_fields[designator_col][designator_value] = fields
        
        # Generate all possible combinations
        bicycles = []
        
        # Get all combinations of designator values
        designator_names = list(designators.keys())
        designator_value_lists = [designators[name] for name in designator_names]
        
        for combination in itertools.product(*designator_value_lists):
            bicycle = {}
            
            # Create ID from combination
            id_parts = []
            designator_values = {}
            
            for i, value in enumerate(combination):
                designator_name = designator_names[i]
                designator_values[designator_name] = value
                # Format the value appropriately for ID
                if isinstance(value, (int, float)) and (isinstance(value, int) or value.is_integer()):
                    # For color values, pad with zeros to 2 digits
                    if designator_name == 'Color':
                        id_parts.append(f"{int(value):02d}")
                    else:
                        id_parts.append(str(int(value)))
                else:
                    id_parts.append(str(value))
            
            bicycle['ID'] = ''.join(id_parts)  # Concatenate all parts directly
            
            # Add general fields
            bicycle.update(general_fields)
            
            # Add designator-specific fields
            for designator_name, value in designator_values.items():
                if designator_name in designator_fields and value in designator_fields[designator_name]:
                    fields = designator_fields[designator_name][value]
                    bicycle.update(fields)
            
            # Convert numeric values to appropriate types and handle boolean-like values
            for key, value in bicycle.items():
                if pd.isna(value):
                    bicycle[key] = None
                elif isinstance(value, (int, float)) and not pd.isna(value):
                    # Convert numeric boolean-like values to TRUE/FALSE strings
                    if key in ['Logo', 'Has suspension'] and value in [0, 1]:
                        bicycle[key] = 'TRUE' if value == 1 else 'FALSE'
                    else:
                        bicycle[key] = str(int(value)) if float(value).is_integer() else str(value)
                else:
                    bicycle[key] = str(value)
            
            bicycles.append(bicycle)
        
        # Convert to JSON string with proper formatting
        return json.dumps(bicycles, indent=4, ensure_ascii=False)
        
    except Exception as e:
        raise Exception(f"Error generating bicycles: {str(e)}")


def main():
    """Main function for testing the bicycle generator."""
    import os
    
    # Get the current directory and construct path to Excel file
    current_dir = os.path.dirname(os.path.abspath(__file__))
    excel_path = os.path.join(current_dir, 'Bicycle.xlsx')
    
    if os.path.exists(excel_path):
        try:
            result = generate_bicycles(excel_path)
            print("Generated bicycles JSON:")
            print(result)
        except Exception as e:
            print(f"Error: {e}")
    else:
        print(f"Excel file not found at: {excel_path}")


if __name__ == "__main__":
    main()
