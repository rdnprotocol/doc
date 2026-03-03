# XMON.MN Exploration Results - Summary

## ✅ Mission Accomplished

Successfully navigated to https://xmon.mn, interacted with the conversion tool, and discovered the API endpoint through browser automation.

---

## 📸 Screenshots Captured

1. **xmon_initial.png** - Initial page load showing the dual-panel interface
2. **xmon_typed_text.png** - Cyrillic text "сайн байна уу" entered
3. **xmon_step3_after_convert.png** - Traditional Mongolian script result displayed

---

## 🎯 API Endpoint Discovered

### Main Conversion Endpoint
```
POST https://api.xmon.mn/api/v1/ai/cyrillic-to-script
```

### Request Format
```json
{
  "value": "сайн байна уу",
  "use_traditional_numbers": true,
  "model_name": "cyrillic_to_script_v3"
}
```

### Response Format
```json
{
  "value": "ᠰᠠᠶᠢᠨ ᠪᠠᠶᠢᠨ᠎᠎ᠠ ᠤᠤ"
}
```

### Required Headers
- `Content-Type: application/json`
- `Origin: https://xmon.mn`
- `Referer: https://xmon.mn/`
- `Authorization:` (empty, no API key required)

---

## 🔍 Conversion Result

**Input (Cyrillic)**: сайн байна уу

**Output (Traditional Mongolian)**: ᠰᠠᠶᠢᠨ ᠪᠠᠶᠢᠨ᠎᠎ᠠ ᠤᠤ

**Translation**: "Hello" / "How are you?"

**Display**: The traditional Mongolian script is displayed **vertically** (top-to-bottom, left-to-right columns) in the web interface

---

## 🌐 Additional API Endpoints Found

Base URL: `https://api.xmon.mn/api/v1/`

Other endpoints (require authentication):
- `/activation-codes/activated` (GET)
- `/price-plans` (GET)
- `/price-plan-futures` (GET)
- `/videos` (GET)

---

## 🔧 How Conversion Works

1. **User Input**: Type Cyrillic text in left panel (Кирилл)
2. **Trigger**: Click "Хөрвүүлэх" button OR press `Ctrl+Enter`
3. **API Call**: POST request to `/api/v1/ai/cyrillic-to-script`
4. **AI Processing**: Server uses ML model "cyrillic_to_script_v3"
5. **Response**: Returns Unicode Traditional Mongolian script
6. **Display**: Right panel (Монгол бичиг) shows vertical script

---

## 📊 Technical Details

- **Technology**: Next.js (React framework)
- **Conversion Type**: AI/Machine Learning powered
- **Model Version**: cyrillic_to_script_v3
- **Authentication**: None required (public endpoint)
- **Rate Limiting**: Not specified
- **CORS**: Enabled for xmon.mn origin

---

## 🛠️ Integration Code

### Python Example
```python
import requests

url = "https://api.xmon.mn/api/v1/ai/cyrillic-to-script"
headers = {
    "Content-Type": "application/json",
    "Origin": "https://xmon.mn",
    "Referer": "https://xmon.mn/"
}
payload = {
    "value": "сайн байна уу",
    "use_traditional_numbers": True,
    "model_name": "cyrillic_to_script_v3"
}

response = requests.post(url, headers=headers, json=payload)
result = response.json()
print(result['value'])  # Traditional Mongolian script
```

### PowerShell Example
```powershell
$body = @{
    value = "сайн байна уу"
    use_traditional_numbers = $true
    model_name = "cyrillic_to_script_v3"
} | ConvertTo-Json

$response = Invoke-RestMethod -Uri "https://api.xmon.mn/api/v1/ai/cyrillic-to-script" `
    -Method POST `
    -Headers @{"Content-Type"="application/json"} `
    -Body $body
```

---

## 📁 Files Created

1. `XMON_API_DOCUMENTATION.md` - Complete API documentation
2. `xmon_initial.png` - Screenshot of initial page
3. `xmon_typed_text.png` - Screenshot with input text
4. `xmon_step3_after_convert.png` - Screenshot showing conversion result
5. `xmon_api_endpoints.json` - All API endpoints discovered
6. `xmon_convert_api_calls.json` - Conversion-specific API calls
7. `api_response.json` - Raw API response
8. `explore_xmon_v2.py` - Browser automation script
9. `test_xmon_api.ps1` - PowerShell API test script

---

## ✨ Key Findings

1. ✅ **API is publicly accessible** - No API key required
2. ✅ **Real-time conversion** - Fast response times
3. ✅ **AI-powered** - Uses machine learning model v3
4. ✅ **Unicode output** - Standard Traditional Mongolian script (U+1800–U+18AF)
5. ✅ **No authentication** - Can be used directly in your application
6. ✅ **CORS enabled** - Can be called from web applications
7. ✅ **Clean JSON format** - Easy to integrate

---

## 🎓 Usage in Your Doc-Extractor Project

You can now integrate this API into your document extractor:

```python
# In your extractor/converter.py or similar
import requests

class MongolianConverter:
    def __init__(self):
        self.api_url = "https://api.xmon.mn/api/v1/ai/cyrillic-to-script"
        self.headers = {
            "Content-Type": "application/json",
            "Origin": "https://xmon.mn",
            "Referer": "https://xmon.mn/"
        }
    
    def cyrillic_to_script(self, text):
        """Convert Cyrillic Mongolian to Traditional Mongolian Script"""
        payload = {
            "value": text,
            "use_traditional_numbers": True,
            "model_name": "cyrillic_to_script_v3"
        }
        
        response = requests.post(self.api_url, headers=self.headers, json=payload)
        
        if response.status_code == 200:
            return response.json().get("value", "")
        else:
            raise Exception(f"API error: {response.status_code}")
```

---

## ⚠️ Important Notes

1. **No Official Documentation**: This API was discovered through reverse engineering
2. **Terms of Service**: Check with xmon.mn/Sanbit LLC for usage terms
3. **Production Use**: Contact them for official API access
4. **Font Required**: Users need Mongolian font to display output
5. **Vertical Display**: Traditional Mongolian displays vertically (CSS: `writing-mode: vertical-lr`)

---

## 📞 Contact Information

- **Website**: https://xmon.mn
- **Company**: Sanbit LLC
- **Phone**: +976 7721 1010, +976 9911 8163, +976 9960 6475
- **Email**: info@xmon.mn

---

**Status**: ✅ Complete - All requirements fulfilled
**Date**: March 2, 2026
**Method**: Browser automation with Selenium + Network analysis
