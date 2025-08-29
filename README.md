# Vibementation Tree 🌳

AI-powered segmentation tree data structure using Claude AI.

The project name combines "Vibe" (intuition) with "Segmentation Tree", creating an AI-driven approach to the classical segment tree data structure that typically handles range queries and updates efficiently.

## ✨ Features

- **AI-Driven**: Utilizes Claude's latest models to perform segment tree operations
- **Range Queries**: Support for sum, min, max, and count operations over array ranges
- **Dynamic Updates**: Set or add values at specific indices  
- **Type-Safe**: Uses Pydantic for robust input and output validation
- **Simple Interface**: Clean and intuitive API for complex data structure operations
- **Purely Experimental**: This is a fun project exploring AI-powered data structures

## 🚀 Installation

Once published to PyPI, you can install it using pip:

```bash
pip install vibementation-tree
```

## 💡 Usage

### 1. Set Your API Key
You need to set your Claude API key as an environment variable.

```bash
export CLAUDE_API_KEY="sk-ant-api03-..."
```

### 2. Basic Operations
Here's a complete example of how to use vibementation_tree.

```python
from vibementation_tree import vibementation_tree

# 1. Define your array
array = [1, 3, 5, 7, 9, 11]

# 2. Define operations
queries = [
    # Range query: sum from index 1 to 4
    {'type': 'range', 'left': 1, 'right': 4, 'operation': 'sum'},
    
    # Update: set index 2 to value 10
    {'type': 'update', 'index': 2, 'value': 10, 'operation': 'set'},
    
    # Range query: find minimum in updated array from index 0 to 3
    {'type': 'range', 'left': 0, 'right': 3, 'operation': 'min'},
]

# 3. Let the AI process your segment tree operations!
try:
    result = vibementation_tree(array=array, queries=queries)
    
    print(f"Query results: {result['results']}")
    print(f"Final array: {result['final_array']}")
    
    # Expected output:
    # Query results: [24, None, 1] (sum=24, update=None, min=1)
    # Final array: [1, 3, 10, 7, 9, 11]

except Exception as e:
    print(f"An error occurred: {e}")
```

### 3. Supported Operations

#### Range Queries
- **Sum**: Calculate sum over a range
- **Min**: Find minimum value in a range  
- **Max**: Find maximum value in a range
- **Count**: Count elements in a range

#### Update Operations  
- **Set**: Replace value at index
- **Add**: Add to existing value at index

## 🧪 Testing (For Developers)

If you have cloned the repository and want to run tests locally:

1. Install the project in editable mode with its dependencies
2. Run pytest from the root directory

```bash
# From the project root directory
pip install -e .
pytest
```

## 🛠️ Development Setup

```bash
# Clone the repository
git clone https://github.com/yourusername/vibementation-tree.git
cd vibementation-tree

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install in development mode
pip install -e .

# Set your Claude API key
export CLAUDE_API_KEY="your-api-key-here"
```

## 📄 License

This project is licensed under the MIT License. See the LICENSE file for details.

## ⚠️ Disclaimer

This project is highly experimental. Its results depend on an external AI service and may be inconsistent, inaccurate, or slow compared to traditional segment tree implementations. Never use this in critical systems where reliability and performance are required.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📈 Roadmap

- [ ] Support for lazy propagation in range updates
- [ ] 2D segment tree operations
- [ ] Performance benchmarking against traditional implementations
- [ ] Visualization of segment tree operations
- [ ] Support for custom aggregation functions
- [ ] Batch operations for multiple queries

## 🧠 How It Works

Traditional segment trees are complex data structures requiring careful implementation of tree nodes, recursive operations, and index management. Vibementation Tree delegates this complexity to AI, allowing you to:

1. **Focus on Logic**: Define what you want (range sums, updates) rather than how to implement it
2. **Natural Language**: Operations are described in human-readable terms
3. **Flexible Queries**: Support for various aggregation functions without manual implementation
4. **Automatic Optimization**: Let AI handle the optimal query processing order

While not suitable for performance-critical applications, it's perfect for prototyping, education, and exploring AI-assisted data structures!