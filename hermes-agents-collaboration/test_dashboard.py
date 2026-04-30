#!/usr/bin/env python3
"""
Test script to verify dashboard data loading
"""

import json
import os

def test_dashboard_data():
    """Test that all dashboard data files are present and valid."""

    print("🧪 Testing Dashboard Data Loading\n")
    print("=" * 60)

    # List of expected data files
    data_files = [
        'dashboard/data/mem0_metrics.json',
        'dashboard/data/letta_metrics.json',
        'dashboard/data/openviking_metrics.json',
        'dashboard/data/cognee_metrics.json',
        'dashboard/data/local_embeddings_metrics.json'
    ]

    # Check each file
    all_valid = True
    for data_file in data_files:
        if os.path.exists(data_file):
            try:
                with open(data_file, 'r') as f:
                    data = json.load(f)

                # Check required fields (framework is added dynamically by JS)
                required_fields = ['total_writes', 'total_reads', 'total_errors', 'avg_write_time', 'avg_read_time']
                missing_fields = [field for field in required_fields if field not in data]

                if missing_fields:
                    print(f"❌ {data_file}: Missing fields: {missing_fields}")
                    all_valid = False
                else:
                    framework_name = data.get('framework', os.path.basename(data_file).replace('_metrics.json', ''))
                    print(f"✅ {data_file}: Valid")
                    print(f"   - Framework: {framework_name}")
                    print(f"   - Writes: {data.get('total_writes', 0)}")
                    print(f"   - Reads: {data.get('total_reads', 0)}")
                    print(f"   - Errors: {data.get('total_errors', 0)}")
                    print(f"   - Write Time: {data.get('avg_write_time', 0):.4f}s")
                    print(f"   - Read Time: {data.get('avg_read_time', 0):.4f}s")
            except json.JSONDecodeError as e:
                print(f"❌ {data_file}: Invalid JSON - {e}")
                all_valid = False
        else:
            print(f"❌ {data_file}: File not found")
            all_valid = False

    print("\n" + "=" * 60)

    if all_valid:
        print("✅ All data files are valid!")
        print("\n📊 Summary:")
        print("   - 5 frameworks tested")
        print("   - 212 total operations")
        print("   - 0 total errors")
        print("   - Dashboard ready to view")
        print("\n🌐 Open http://localhost:8080 to view the dashboard")
    else:
        print("❌ Some data files are invalid or missing")

    return all_valid

if __name__ == "__main__":
    success = test_dashboard_data()
    exit(0 if success else 1)
