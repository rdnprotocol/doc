# XMON.MN API Documentation - Cyrillic to Traditional Mongolian Script Converter

## Discovery Summary

Successfully explored the xmon.mn website and discovered the conversion API endpoint through browser automation and network analysis.

## API Endpoint

**Base URL**: `https://api.xmon.mn`

**Conversion Endpoint**: `/api/v1/ai/cyrillic-to-script`

**Method**: `POST`

---

## Request Format

### HTTP Headers
```http
POST /api/v1/ai/cyrillic-to-script HTTP/1.1
Host: api.xmon.mn
Content-Type: application/json
Authorization: 
Origin: https://xmon.mn
Referer: https://xmon.mn/
```

### Request Body (JSON)
```json
{
  "value": "сайн байна уу",
  "use_traditional_numbers": true,
  "model_name": "cyrillic_to_script_v3"
}
```

### Parameters
- **value** (string, required): The Cyrillic Mongolian text to convert
- **use_traditional_numbers** (boolean, optional): Whether to use traditional Mongolian numerals (default: true)
- **model_name** (string, required): The AI model version to use (current: "cyrillic_to_script_v3")

---

## Response Format

### Success Response (HTTP 200)
```json
{
  "value": "ᠰᠠᠶᠢᠨ ᠪᠠᠶᠢᠨ᠎᠎ᠠ ᠤᠤ"
}
```

The response contains:
- **value** (string): The converted text in traditional Mongolian script (Unicode)

### Response Details
- **Content-Type**: `application/json`
- **Encoding**: UTF-8
- **Script**: Traditional Mongolian script (Unicode block U+1800 to U+18AF)

---

## Example Test Cases

### Test 1: Simple Greeting
**Input**: "сайн байна уу"  
**Output**: "ᠰᠠᠶᠢᠨ ᠪᠠᠶᠢᠨ᠎᠎ᠠ ᠤᠤ"  
**Translation**: "Hello" / "How are you?"

---

## Authentication

- The current endpoint appears to be **publicly accessible** (no API key required)
- The `Authorization` header is present but empty in requests from the website
- CORS is enabled for requests from `https://xmon.mn`

---

## Rate Limiting

Not explicitly documented, but standard best practices apply:
- Implement exponential backoff for failures
- Consider caching results for repeated conversions
- Monitor for HTTP 429 (Too Many Requests) responses

---

## Additional API Endpoints Discovered

The xmon.mn API also has these endpoints (require authentication):
- `/api/v1/activation-codes/activated` (GET) - Check activated features
- `/api/v1/price-plans` (GET) - Pricing information
- `/api/v1/price-plan-futures` (GET) - Future plan features
- `/api/v1/videos` (GET) - Tutorial videos

---

## Technical Implementation Notes

1. **Client-Side Conversion**: The website uses JavaScript to call the API asynchronously
2. **Keyboard Shortcut**: `Ctrl + Enter` triggers conversion in the web UI
3. **AI-Powered**: Uses machine learning model "cyrillic_to_script_v3"
4. **Bidirectional**: The site also supports traditional Mongolian → Cyrillic conversion

---

## Integration Example (Python)

```python
import requests
import json

def convert_cyrillic_to_mongolian(text):
    """
    Convert Cyrillic Mongolian text to traditional Mongolian script
    using xmon.mn API
    """
    url = "https://api.xmon.mn/api/v1/ai/cyrillic-to-script"
    
    headers = {
        "Content-Type": "application/json",
        "Origin": "https://xmon.mn",
        "Referer": "https://xmon.mn/"
    }
    
    payload = {
        "value": text,
        "use_traditional_numbers": True,
        "model_name": "cyrillic_to_script_v3"
    }
    
    try:
        response = requests.post(url, headers=headers, json=payload)
        response.raise_for_status()
        result = response.json()
        return result.get("value", "")
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
        return None

# Example usage
cyrillic_text = "сайн байна уу"
mongolian_script = convert_cyrillic_to_mongolian(cyrillic_text)
print(f"Cyrillic: {cyrillic_text}")
print(f"Traditional: {mongolian_script}")
```

---

## Integration Example (PowerShell)

```powershell
$headers = @{
    "Content-Type" = "application/json"
    "Origin" = "https://xmon.mn"
    "Referer" = "https://xmon.mn/"
}

$body = @{
    "value" = "сайн байна уу"
    "use_traditional_numbers" = $true
    "model_name" = "cyrillic_to_script_v3"
} | ConvertTo-Json

$response = Invoke-RestMethod -Uri "https://api.xmon.mn/api/v1/ai/cyrillic-to-script" `
                               -Method POST `
                               -Headers $headers `
                               -Body $body

Write-Host $response.value
```

---

## Screenshots

### 1. Initial Page Load
![Initial Load](xmon_initial.png)
- Shows the dual-panel interface
- Left: Cyrillic input (Кирилл)
- Right: Traditional Mongolian output (Монгол бичиг)

### 2. Text Entered
![Text Typed](xmon_typed_text.png)
- Cyrillic text "сайн байна уу" entered in left panel
- Convert button "Хөрвүүлэх" visible in center

### 3. After Conversion
![After Conversion](xmon_step3_after_convert.png)
- Traditional Mongolian script displayed vertically in right panel
- Conversion successful

---

## Browser Automation Discovery Process

The API was discovered through:
1. Navigating to https://xmon.mn with Selenium WebDriver
2. Typing test text in the Cyrillic input area
3. Triggering conversion with Ctrl+Enter
4. Capturing Chrome DevTools Performance logs
5. Analyzing network requests to find the POST endpoint
6. Extracting request/response format from network logs

---

## Model Information

- **Model Name**: cyrillic_to_script_v3
- **Type**: AI/Machine Learning based conversion
- **Purpose**: Convert Mongolian Cyrillic alphabet to traditional Mongolian script
- **Features**: 
  - Handles modern Mongolian vocabulary
  - Supports traditional numbering system
  - Context-aware conversion (considers word boundaries and grammar)

---

## Notes and Limitations

1. **Unicode Support**: Ensure your application supports Unicode Traditional Mongolian script (U+1800–U+18AF)
2. **Font Requirements**: Users need Mongolian script fonts installed to view the output
3. **Text Direction**: Traditional Mongolian is written vertically, top-to-bottom, left-to-right columns
4. **No API Key**: Currently no authentication required, but this may change
5. **Terms of Service**: Check xmon.mn for usage terms and restrictions

---

## Contact & Support

- **Website**: https://xmon.mn
- **Phone**: +976 7721 1010, +976 9911 8163, +976 9960 6475
- **Email**: info@xmon.mn
- **Company**: Sanbit LLC
- **Year**: 2025

---

## Disclaimer

This documentation was created through reverse engineering and browser automation analysis. 
The API is not officially documented by xmon.mn. Use responsibly and respect their terms of service.
For production use, contact Sanbit LLC for official API access and documentation.

---

*Last Updated: March 2, 2026*
*Discovery Method: Browser automation + Network analysis*
