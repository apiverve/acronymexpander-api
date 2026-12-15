# Acronym Expander API - Dart/Flutter Client

Acronym Expander resolves acronyms and abbreviations into their full meanings, each with a category and a short description. Submit any short term up to 20 characters to get up to five meanings, most common first, from a dataset of about 67,000 acronyms built from open encyclopedic reference data, the US National Library of Medicine and US government lists.

[![pub package](https://img.shields.io/pub/v/apiverve_acronymexpander.svg)](https://pub.dev/packages/apiverve_acronymexpander)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

This is the Dart/Flutter client for the [Acronym Expander API](https://apiverve.com/marketplace/acronymexpander?utm_source=dart&utm_medium=referral&utm_content=readme).

## Installation

Add this to your `pubspec.yaml`:

```yaml
dependencies:
  apiverve_acronymexpander: ^1.2.8
```

Then run:

```bash
dart pub get
# or for Flutter
flutter pub get
```

## Usage

```dart
import 'package:apiverve_acronymexpander/apiverve_acronymexpander.dart';

void main() async {
  final client = AcronymexpanderClient('YOUR_API_KEY');

  try {
    final response = await client.execute({
      'acronym': 'API',
      'context': 'General'
    });

    print('Status: ${response.status}');
    print('Data: ${response.data}');
  } catch (e) {
    print('Error: $e');
  }
}
```

## Response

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

## API Reference

- **API Home:** [Acronym Expander API](https://apiverve.com/marketplace/acronymexpander?utm_source=dart&utm_medium=referral&utm_content=readme)
- **Documentation:** [docs.apiverve.com/ref/acronymexpander](https://docs.apiverve.com/ref/acronymexpander?utm_source=dart&utm_medium=referral&utm_content=readme)

## Authentication

All requests require an API key. Get yours at [apiverve.com](https://apiverve.com?utm_source=dart&utm_medium=referral&utm_content=readme).

## License

MIT License - see [LICENSE](LICENSE) for details.

---

Built with Dart for [APIVerve](https://apiverve.com?utm_source=dart&utm_medium=referral&utm_content=readme)
