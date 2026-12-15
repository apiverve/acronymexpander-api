Acronym Expander API
============

Acronym Expander resolves acronyms and abbreviations into their full meanings, each with a category and a short description. Submit any short term up to 20 characters to get up to five meanings, most common first, from a dataset of about 67,000 acronyms built from open encyclopedic reference data, the US National Library of Medicine and US government lists.


[![PyPI version](https://img.shields.io/pypi/v/apiverve-acronymexpander.svg)](https://pypi.org/project/apiverve-acronymexpander/)

This is a Python wrapper for the [Acronym Expander API](https://apiverve.com/marketplace/acronymexpander?utm_source=pypi&utm_medium=referral&utm_content=readme)

---

## Installation

Using `pip`:

```bash
pip install apiverve-acronymexpander
```

Using `pip3`:

```bash
pip3 install apiverve-acronymexpander
```

---

## Configuration

Before using the Acronym Expander API client, you have to setup your account and obtain your API Key.
You can get it by signing up at [https://apiverve.com](https://apiverve.com?utm_source=pypi&utm_medium=referral&utm_content=readme)

---

## Quick Start

Here's a simple example to get you started quickly:

```python
from apiverve_acronymexpander.apiClient import AcronymexpanderAPIClient

# Initialize the client with your APIVerve API key
api = AcronymexpanderAPIClient("[YOUR_API_KEY]")

query = {
    "acronym": "API",
    "context": "General"
}

try:
    # Make the API call
    result = api.execute(query)

    # Print the result
    print(result)
except Exception as e:
    print(f"Error: {e}")
```

---

## Usage

The Acronym Expander API documentation is found here: [https://docs.apiverve.com/ref/acronymexpander](https://docs.apiverve.com/ref/acronymexpander?utm_source=pypi&utm_medium=referral&utm_content=readme).
You can find parameters, example responses, and status codes documented here.

### Setup

```python
# Import the client module
from apiverve_acronymexpander.apiClient import AcronymexpanderAPIClient

# Initialize the client with your APIVerve API key
api = AcronymexpanderAPIClient("[YOUR_API_KEY]")
```

---

## Perform Request

Using the API client, you can perform requests to the API.

###### Define Query

```python
query = {
    "acronym": "API",
    "context": "General"
}
```

###### Simple Request

```python
# Make a request to the API
result = api.execute(query)

# Print the result
print(result)
```

###### Example Response

```json
{
  "status": "ok",
  "error": null,
  "data": {
    "acronym": "API",
    "expansions": [
      {
        "expansion": "Application Programming Interface",
        "description": "A set of rules that lets software programs talk to each other",
        "category": "technology"
      },
      {
        "expansion": "American Petroleum Institute",
        "description": "U.S. trade association for the oil and natural gas industry",
        "category": "business"
      },
      {
        "expansion": "Analytical Profile Index",
        "description": "Microbiological method for rapid identification of bacteria based on biochemical tests",
        "category": "general"
      },
      {
        "expansion": "Academia pro Interlingua",
        "description": "Organization initially dedicated to propagating Latino sine Flexione (also called Interlingua)",
        "category": "education"
      },
      {
        "expansion": "Automobile Products of India",
        "description": "Indian automotive company",
        "category": "business"
      }
    ],
    "most_common": {
      "expansion": "Application Programming Interface",
      "description": "A set of rules that lets software programs talk to each other",
      "category": "technology"
    },
    "source": "dictionary",
    "context_provided": "software"
  }
}
```

---

## Error Handling

The API client provides comprehensive error handling through the `AcronymexpanderAPIClientError` exception. Here are some examples:

### Basic Error Handling

```python
from apiverve_acronymexpander.apiClient import AcronymexpanderAPIClient, AcronymexpanderAPIClientError

api = AcronymexpanderAPIClient("[YOUR_API_KEY]")

query = {
    "acronym": "API",
    "context": "General"
}

try:
    result = api.execute(query)
    print("Success!")
    print(result)
except AcronymexpanderAPIClientError as e:
    print(f"API Error: {e.message}")
    if e.status_code:
        print(f"Status Code: {e.status_code}")
    if e.response:
        print(f"Response: {e.response}")
```

### Handling Specific Error Types

```python
from apiverve_acronymexpander.apiClient import AcronymexpanderAPIClient, AcronymexpanderAPIClientError

api = AcronymexpanderAPIClient("[YOUR_API_KEY]")

query = {
    "acronym": "API",
    "context": "General"
}

try:
    result = api.execute(query)

    # Check for successful response
    if result.get('status') == 'success':
        print("Request successful!")
        print(result.get('data'))
    else:
        print(f"API returned an error: {result.get('error')}")

except AcronymexpanderAPIClientError as e:
    # Handle API client errors
    if e.status_code == 401:
        print("Unauthorized: Invalid API key")
    elif e.status_code == 429:
        print("Rate limit exceeded")
    elif e.status_code >= 500:
        print("Server error - please try again later")
    else:
        print(f"API error: {e.message}")
except Exception as e:
    # Handle unexpected errors
    print(f"Unexpected error: {str(e)}")
```

### Using Context Manager (Recommended)

The client supports the context manager protocol for automatic resource cleanup:

```python
from apiverve_acronymexpander.apiClient import AcronymexpanderAPIClient, AcronymexpanderAPIClientError

query = {
    "acronym": "API",
    "context": "General"
}

# Using context manager ensures proper cleanup
with AcronymexpanderAPIClient("[YOUR_API_KEY]") as api:
    try:
        result = api.execute(query)
        print(result)
    except AcronymexpanderAPIClientError as e:
        print(f"Error: {e.message}")
# Session is automatically closed here
```

---

## Advanced Features

### Debug Mode

Enable debug logging to see detailed request and response information:

```python
from apiverve_acronymexpander.apiClient import AcronymexpanderAPIClient

# Enable debug mode
api = AcronymexpanderAPIClient("[YOUR_API_KEY]", debug=True)

query = {
    "acronym": "API",
    "context": "General"
}

# Debug information will be printed to console
result = api.execute(query)
```

### Manual Session Management

If you need to manually manage the session lifecycle:

```python
from apiverve_acronymexpander.apiClient import AcronymexpanderAPIClient

api = AcronymexpanderAPIClient("[YOUR_API_KEY]")

query = {
    "acronym": "API",
    "context": "General"
}

try:
    result = api.execute(query)
    print(result)
finally:
    # Manually close the session when done
    api.close()
```

---

## Customer Support

Need any assistance? [Get in touch with Customer Support](https://apiverve.com/contact?utm_source=pypi&utm_medium=referral&utm_content=readme).

---

## Updates
Stay up to date by following [@apiverveHQ](https://twitter.com/apiverveHQ) on Twitter.

---

## Legal

All usage of the APIVerve website, API, and services is subject to the [APIVerve Terms of Service](https://apiverve.com/terms?utm_source=pypi&utm_medium=referral&utm_content=readme) and all legal documents and agreements.

---

## License
Licensed under the MIT License (MIT)

Copyright (&copy;) 2026 APIVerve, and EvlarSoft LLC

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
