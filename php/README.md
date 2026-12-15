# Acronym Expander API - PHP Package

Acronym Expander resolves acronyms and abbreviations into their full meanings, each with a category and a short description. Submit any short term up to 20 characters to get up to five meanings, most common first, from a dataset of about 67,000 acronyms built from open encyclopedic reference data, the US National Library of Medicine and US government lists.

## Installation

Install via Composer:

```bash
composer require apiverve/acronymexpander
```

## Getting Started

Get your API key at [APIVerve](https://apiverve.com)

### Basic Usage

```php
<?php

require_once 'vendor/autoload.php';

use APIVerve\Acronymexpander\Client;

// Initialize the client
$client = new Client('YOUR_API_KEY');

// Make a request
$response = $client->execute([
    'acronym' => 'API',
    'context' => 'General'
]);

// Print the response
print_r($response);
```


### Error Handling

```php
use APIVerve\Acronymexpander\Client;
use APIVerve\Acronymexpander\Exceptions\APIException;
use APIVerve\Acronymexpander\Exceptions\ValidationException;

try {
    $response = $client->execute(['acronym' => 'API', 'context' => 'General']);
    print_r($response['data']);
} catch (ValidationException $e) {
    echo "Validation error: " . implode(', ', $e->getErrors());
} catch (APIException $e) {
    echo "API error: " . $e->getMessage();
    echo "Status code: " . $e->getStatusCode();
}
```

### Debug Mode

```php
// Enable debug logging
$client = new Client(
    apiKey: 'YOUR_API_KEY',
    debug: true
);
```

## Example Response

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

## Requirements

- PHP 7.4 or higher
- Guzzle HTTP client

## Documentation

For more information, visit the [API Documentation](https://docs.apiverve.com/ref/acronymexpander?utm_source=packagist&utm_medium=referral&utm_content=readme).

## Support

- Website: [https://apiverve.com/marketplace/acronymexpander?utm_source=php&utm_medium=referral&utm_content=readme](https://apiverve.com/marketplace/acronymexpander?utm_source=php&utm_medium=referral&utm_content=readme)
- Email: hello@apiverve.com

## License

This package is available under the [MIT License](LICENSE).
