import os
import json
import requests
from pydantic import BaseModel, Field
from typing import TypeVar, List, Union, Optional

class RangeQuery(BaseModel):
    """Represents a range query on the segment tree."""
    left: int = Field(..., description="Left boundary of the range (inclusive)")
    right: int = Field(..., description="Right boundary of the range (inclusive)")
    operation: str = Field(..., description="Operation to perform: 'sum', 'min', 'max', 'count'")

class UpdateQuery(BaseModel):
    """Represents an update operation on the segment tree."""
    index: int = Field(..., description="Index to update")
    value: Union[int, float] = Field(..., description="New value to set or add")
    operation: str = Field(..., description="Update operation: 'set' or 'add'")

class VibementationRequest(BaseModel):
    """Request model for AI-powered segmentation tree operations."""
    prompt: str = Field(
        "You are a data structure expert specializing in segment trees. "
        "Perform the requested operations on the given array using segment tree logic. "
        "For range queries, calculate the result efficiently. For updates, modify the array and return the updated state. "
        "Always maintain the segment tree invariants and provide accurate results.",
        description="Instruction for the AI"
    )
    array: List[Union[int, float]] = Field(..., description="The input array to build segment tree from")
    queries: List[Union[RangeQuery, UpdateQuery]] = Field(..., description="List of queries to process")

class VibementationResponse(BaseModel):
    """Response model for segmentation tree operations."""
    results: List[Union[int, float, None]] = Field(..., description="Results for each query in order")
    final_array: List[Union[int, float]] = Field(..., description="Final state of the array after all updates")

def vibementation_tree(array: List[Union[int, float]], queries: List[dict]) -> VibementationResponse:
    """
    AI-powered segmentation tree operations using Claude.

    Args:
        array: The input array to process
        queries: List of query dictionaries with 'type', and operation-specific fields

    Returns:
        VibementationResponse with query results and final array state
    """
    # Convert query dictionaries to Pydantic models
    processed_queries = []
    for query in queries:
        if query.get('type') == 'range':
            processed_queries.append(RangeQuery(
                left=query['left'],
                right=query['right'],
                operation=query['operation']
            ))
        elif query.get('type') == 'update':
            processed_queries.append(UpdateQuery(
                index=query['index'],
                value=query['value'],
                operation=query['operation']
            ))

    # Construct the request data
    request_data = VibementationRequest(
        array=array,
        queries=processed_queries
    )

    # Call the AI and get structured output
    response_model = structured_output(
        content=request_data.model_dump_json(indent=2),
        response_format=VibementationResponse,
    )
    
    return response_model

# --- Claude API Integration ---

T = TypeVar("T", bound=BaseModel)

def structured_output(
    content: str,
    response_format: T,
    model: str = "claude-3-sonnet-20240229",
) -> T:
    """
    Send a request to the Claude API and get a structured Pydantic model output.

    Args:
        content: The input content to send to the API
        response_format: The expected response format as a Pydantic model
        model: The Claude model to use (default: "claude-3-sonnet-20240229")

    Returns:
        A Pydantic model instance containing the structured response.
    """
    # Retrieve the Claude API key from the environment variables
    api_key = os.environ.get("CLAUDE_API_KEY")
    if not api_key:
        raise ValueError("The CLAUDE_API_KEY environment variable is not set!")
        
    # Get the JSON schema for the response format
    schema = response_format.model_json_schema()
    
    # Create the prompt with schema information
    prompt = f"""
{content}

Please respond with a JSON object that matches this exact schema:
{json.dumps(schema, indent=2)}

Process each query in order:
- For range queries: Calculate sum/min/max/count over the specified range
- For update queries: Modify the array at the given index

Return only the JSON object, no other text.
"""

    # Send the request to the Claude API
    headers = {
        "Content-Type": "application/json",
        "x-api-key": api_key,
        "anthropic-version": "2023-06-01"
    }
    
    data = {
        "model": model,
        "max_tokens": 2000,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ]
    }
    
    response = requests.post(
        "https://api.anthropic.com/v1/messages",
        headers=headers,
        json=data
    )
    
    if response.status_code != 200:
        raise ValueError(f"Claude API request failed: {response.status_code} - {response.text}")
    
    response_data = response.json()
    content_text = response_data["content"][0]["text"]
    
    # Parse the JSON response
    try:
        json_response = json.loads(content_text)
        return response_format(**json_response)
    except json.JSONDecodeError as e:
        raise ValueError(f"Failed to parse JSON response: {e}\nResponse: {content_text}")
    except Exception as e:
        raise ValueError(f"Failed to create response model: {e}\nResponse: {content_text}")