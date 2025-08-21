"""
Test module for the bicycle generator.

This module contains automated tests to verify the bicycle generator
produces correct output from Excel input files.
"""

import unittest
import json
import os
import tempfile
import pandas as pd
from bicycle_generator import generate_bicycles


class TestBicycleGenerator(unittest.TestCase):
    """Test cases for the bicycle generator module."""
    
    def setUp(self):
        """Set up test fixtures before each test method."""
        self.excel_path = os.path.join(os.path.dirname(__file__), 'Bicycle.xlsx')
        
    def test_generate_bicycles_basic_functionality(self):
        """Test that the generator produces valid JSON output."""
        result = generate_bicycles(self.excel_path)
        
        # Verify the result is valid JSON
        data = json.loads(result)
        
        # Verify it's a list
        self.assertIsInstance(data, list)
        
        # Verify we have bicycles
        self.assertGreater(len(data), 0)
        
        # Verify each bicycle has required ID field
        for bicycle in data:
            self.assertIn('ID', bicycle)
            self.assertIsInstance(bicycle['ID'], str)
            self.assertGreater(len(bicycle['ID']), 0)
    
    def test_specific_bicycle_examples(self):
        """Test that specific bicycles from the task examples are generated correctly."""
        result = generate_bicycles(self.excel_path)
        data = json.loads(result)
        
        # Create a lookup dictionary for quick access
        bicycles_by_id = {bike['ID']: bike for bike in data}
        
        # Test first example: CITY-R26SSH1-01
        expected_id_1 = "CITY-R26SSH1-01"
        self.assertIn(expected_id_1, bicycles_by_id)
        
        bike_1 = bicycles_by_id[expected_id_1]
        expected_bike_1 = {
            "ID": "CITY-R26SSH1-01",
            "Manufacturer": "Bikes INC",
            "Type": "City",
            "Frame type": "Diamond",
            "Frame material": "Aluminum",
            "Brake type": "Rim",
            "Brake warranty": "2 years",
            "Operating temperature": "0 - 40 °C",
            "Wheel diameter": "26″",
            "Recommended height": "168-174 cm",
            "Frame height": "16 in",
            "Groupset manufacturer": "Shimano",
            "Groupset name": "Acera",
            "Gears": "27",
            "Has suspension": "FALSE",
            "Suspension travel": "Not applicable",
            "Frame color": "RED",
            "Logo": "TRUE"
        }
        
        for key, expected_value in expected_bike_1.items():
            self.assertEqual(bike_1[key], expected_value, 
                           f"Mismatch in {key}: expected {expected_value}, got {bike_1[key]}")
        
        # Test second example: CITY-D27MSH3C08
        expected_id_2 = "CITY-D27MSH3C08"
        self.assertIn(expected_id_2, bicycles_by_id)
        
        bike_2 = bicycles_by_id[expected_id_2]
        expected_bike_2 = {
            "ID": "CITY-D27MSH3C08",
            "Manufacturer": "Bikes INC",
            "Type": "City",
            "Frame type": "Diamond",
            "Frame material": "Aluminum",
            "Brake type": "Disc",
            "Brake warranty": "5 years",
            "Operating temperature": "-20 - 50 °C",
            "Wheel diameter": "27″",
            "Recommended height": "174-180 cm",
            "Frame height": "18 in",
            "Groupset manufacturer": "Shimano",
            "Groupset name": "Tourney",
            "Gears": "18",
            "Has suspension": "TRUE",
            "Suspension travel": "80 mm",
            "Frame color": "CYAN",
            "Logo": "FALSE"
        }
        
        for key, expected_value in expected_bike_2.items():
            self.assertEqual(bike_2[key], expected_value,
                           f"Mismatch in {key}: expected {expected_value}, got {bike_2[key]}")
    
    def test_total_bicycle_count(self):
        """Test that the correct number of bicycles are generated."""
        result = generate_bicycles(self.excel_path)
        data = json.loads(result)
        
        # Calculate expected number of combinations
        # Model number: 1, Brakes: 2, Wheels: 3, Frame size: 3, 
        # Groupset: 6, Suspension: 3, Color: 17
        expected_count = 1 * 2 * 3 * 3 * 6 * 3 * 17
        self.assertEqual(len(data), expected_count)
    
    def test_id_format_correctness(self):
        """Test that all generated IDs follow the correct format."""
        result = generate_bicycles(self.excel_path)
        data = json.loads(result)
        
        for bicycle in data:
            bike_id = bicycle['ID']
            
            # All IDs should start with "CITY-"
            self.assertTrue(bike_id.startswith('CITY-'))
            
            # IDs should end with a two-digit color code
            self.assertTrue(bike_id[-2:].isdigit())
            
            # Color codes should be zero-padded (01-17)
            color_code = int(bike_id[-2:])
            self.assertGreaterEqual(color_code, 1)
            self.assertLessEqual(color_code, 17)
    
    def test_field_completeness(self):
        """Test that all bicycles have all required fields."""
        result = generate_bicycles(self.excel_path)
        data = json.loads(result)
        
        required_fields = {
            'ID', 'Manufacturer', 'Type', 'Frame type', 'Frame material',
            'Brake type', 'Brake warranty', 'Operating temperature',
            'Wheel diameter', 'Recommended height', 'Frame height',
            'Groupset manufacturer', 'Groupset name', 'Gears',
            'Has suspension', 'Suspension travel', 'Frame color', 'Logo'
        }
        
        for bicycle in data:
            bicycle_fields = set(bicycle.keys())
            self.assertTrue(required_fields.issubset(bicycle_fields),
                          f"Missing fields: {required_fields - bicycle_fields}")
    
    def test_boolean_field_formatting(self):
        """Test that boolean-like fields are formatted as TRUE/FALSE strings."""
        result = generate_bicycles(self.excel_path)
        data = json.loads(result)
        
        for bicycle in data:
            # Test Has suspension field
            self.assertIn(bicycle['Has suspension'], ['TRUE', 'FALSE'])
            
            # Test Logo field
            self.assertIn(bicycle['Logo'], ['TRUE', 'FALSE'])
    
    def test_invalid_file_path(self):
        """Test that appropriate error is raised for invalid file path."""
        with self.assertRaises(Exception):
            generate_bicycles('/nonexistent/path/to/file.xlsx')
    
    def test_json_output_format(self):
        """Test that the output is properly formatted JSON."""
        result = generate_bicycles(self.excel_path)
        
        # Should be valid JSON
        data = json.loads(result)
        
        # Should be a list of dictionaries
        self.assertIsInstance(data, list)
        for item in data:
            self.assertIsInstance(item, dict)
        
        # Should be able to convert back to JSON
        json_string = json.dumps(data)
        self.assertIsInstance(json_string, str)


class TestBicycleGeneratorWithCustomData(unittest.TestCase):
    """Test cases with custom test data."""
    
    def create_test_excel_file(self):
        """Create a minimal test Excel file for testing."""
        # Create a temporary Excel file with minimal data
        temp_file = tempfile.NamedTemporaryFile(suffix='.xlsx', delete=False)
        temp_path = temp_file.name
        temp_file.close()
        
        # Create ID sheet
        id_data = {
            'Model': ['TEST-'],
            'Type': ['A', 'B'],
            'Color': [1, 2]
        }
        id_df = pd.DataFrame(dict([(k, pd.Series(v)) for k, v in id_data.items()]))
        
        # Create GENERAL sheet
        general_data = {
            'Brand': ['Test Brand'],
            'Category': ['Test Category']
        }
        general_df = pd.DataFrame(general_data)
        
        # Create type-specific sheet
        type_data = {
            'Type': ['A', 'B'],
            'Feature': ['Feature A', 'Feature B']
        }
        type_df = pd.DataFrame(type_data)
        
        # Create color-specific sheet
        color_data = {
            'Color': [1, 2],
            'Color Name': ['Red', 'Blue']
        }
        color_df = pd.DataFrame(color_data)
        
        # Write to Excel
        with pd.ExcelWriter(temp_path, engine='openpyxl') as writer:
            id_df.to_excel(writer, sheet_name='ID', index=False)
            general_df.to_excel(writer, sheet_name='GENERAL', index=False)
            type_df.to_excel(writer, sheet_name='1', index=False)
            color_df.to_excel(writer, sheet_name='2', index=False)
        
        return temp_path
    
    def test_minimal_excel_file(self):
        """Test with a minimal Excel file to verify core functionality."""
        temp_path = self.create_test_excel_file()
        
        try:
            result = generate_bicycles(temp_path)
            data = json.loads(result)
            
            # Should generate 4 bicycles (2 types × 2 colors)
            self.assertEqual(len(data), 4)
            
            # Check IDs
            expected_ids = ['TEST-A01', 'TEST-A02', 'TEST-B01', 'TEST-B02']
            actual_ids = [bike['ID'] for bike in data]
            
            for expected_id in expected_ids:
                self.assertIn(expected_id, actual_ids)
            
        finally:
            # Clean up
            os.unlink(temp_path)


if __name__ == '__main__':
    unittest.main(verbosity=2)
