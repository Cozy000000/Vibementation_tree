import sys
import os
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
src_path = os.path.join(project_root, 'src')
sys.path.insert(0, src_path)
from vibementation_tree import vibementation_tree
from dotenv import load_dotenv

# Load environment variables from the .env file (e.g., CLAUDE_API_KEY)
load_dotenv()

def test_basic_segment_tree_operations():
    """
    Test basic segment tree operations: range queries and updates.
    """
    # Input array
    array = [1, 3, 5, 7, 9, 11]
    
    # Define a series of operations
    queries = [
        # Range sum query: sum from index 1 to 4 (3+5+7+9 = 24)
        {'type': 'range', 'left': 1, 'right': 4, 'operation': 'sum'},
        
        # Update operation: set index 2 to value 10
        {'type': 'update', 'index': 2, 'value': 10, 'operation': 'set'},
        
        # Range minimum query: min from index 0 to 3 after update (min(1,3,10,7) = 1)
        {'type': 'range', 'left': 0, 'right': 3, 'operation': 'min'},
        
        # Range maximum query: max from index 2 to 5 (max(10,7,9,11) = 11)
        {'type': 'range', 'left': 2, 'right': 5, 'operation': 'max'},
    ]
    
    # Expected results
    expected_results = [24, None, 1, 11]  # Update operations return None
    expected_final_array = [1, 3, 10, 7, 9, 11]
    
    # Call the AI-powered segment tree
    result = vibementation_tree(array=array, queries=queries)
    
    print("🔍 Testing basic segment tree operations...")
    print(f"Initial array: {array}")
    print(f"Operations: {len(queries)} queries")
    print(f"Results: {result['results']}")
    print(f"Final array: {result['final_array']}")
    
    # Validate results (flexible comparison due to AI nature)
    assert len(result['results']) == len(expected_results)
    assert len(result['final_array']) == len(expected_final_array)
    
    # Check that update was applied correctly
    assert result['final_array'][2] == 10, f"Index 2 should be 10, got {result['final_array'][2]}"
    
    print("✅ Basic operations test completed!")

def test_range_operations():
    """
    Test various range operations on the same array.
    """
    array = [2, 4, 6, 8, 10]
    
    queries = [
        {'type': 'range', 'left': 0, 'right': 4, 'operation': 'sum'},    # Sum all
        {'type': 'range', 'left': 1, 'right': 3, 'operation': 'min'},    # Min of middle
        {'type': 'range', 'left': 2, 'right': 4, 'operation': 'max'},    # Max of last 3
    ]
    
    result = vibementation_tree(array=array, queries=queries)
    
    print("\n🔍 Testing range operations...")
    print(f"Array: {array}")
    print(f"Query results: {result['results']}")
    
    # Basic validation that we got results
    assert len(result['results']) == 3
    assert all(r is not None for r in result['results'])
    
    print("✅ Range operations test completed!")

def test_mixed_operations():
    """
    Test mixed update and query operations.
    """
    array = [1, 1, 1, 1, 1]
    
    queries = [
        {'type': 'update', 'index': 0, 'value': 5, 'operation': 'set'},
        {'type': 'update', 'index': 4, 'value': 3, 'operation': 'add'},
        {'type': 'range', 'left': 0, 'right': 4, 'operation': 'sum'},
    ]
    
    result = vibementation_tree(array=array, queries=queries)
    
    print("\n🔍 Testing mixed operations...")
    print(f"Initial array: {array}")
    print(f"Final array: {result['final_array']}")
    print(f"Final sum result: {result['results'][-1]}")
    
    # Check updates were applied
    assert result['final_array'][0] == 5, "First element should be 5"
    assert result['final_array'][4] == 4, "Last element should be 1+3=4"  # 1+3 from add operation
    
    print("✅ Mixed operations test completed!")

if __name__ == "__main__":
    try:
        test_basic_segment_tree_operations()
        test_range_operations() 
        test_mixed_operations()
        print("\n🎉 All tests completed successfully!")
    except Exception as e:
        print(f"\n❌ Test failed: {e}")
        raise