"""
Script to properly interact with xmon.mn conversion tool
"""
import time
import json
import sys
import io
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys

# Fix encoding for Windows console
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

def explore_xmon_conversion():
    options = webdriver.ChromeOptions()
    options.add_argument('--start-maximized')
    options.set_capability('goog:loggingPrefs', {'performance': 'ALL'})
    
    print("Starting browser...")
    driver = webdriver.Chrome(options=options)
    
    try:
        print("\n1. Navigating to https://xmon.mn...")
        driver.get("https://xmon.mn")
        time.sleep(3)
        
        print("2. Taking initial screenshot...")
        driver.save_screenshot("xmon_step1_loaded.png")
        
        # Find the textarea
        print("\n3. Finding text input...")
        textareas = driver.find_elements(By.TAG_NAME, "textarea")
        if not textareas:
            print("ERROR: No textarea found!")
            return
        
        # Use the first visible textarea (left side - Cyrillic input)
        cyrillic_input = None
        for ta in textareas:
            if ta.is_displayed():
                cyrillic_input = ta
                break
        
        if not cyrillic_input:
            print("ERROR: No visible textarea!")
            return
        
        print("   Found input textarea")
        
        # Type the test text
        print("\n4. Typing Cyrillic text...")
        cyrillic_input.click()
        time.sleep(0.5)
        cyrillic_input.clear()
        test_text = "сайн байна уу"
        cyrillic_input.send_keys(test_text)
        time.sleep(1)
        
        driver.save_screenshot("xmon_step2_typed.png")
        print("   Text entered successfully")
        
        # Find the convert button - it should contain "Хөрвүүлэх" or be a submit button
        print("\n5. Finding convert button...")
        
        # Enable network logging
        driver.execute_cdp_cmd('Network.enable', {})
        
        # Method 1: Try using Ctrl+Enter shortcut
        print("   Trying Ctrl+Enter shortcut...")
        cyrillic_input.send_keys(Keys.CONTROL, Keys.ENTER)
        time.sleep(3)  # Wait for conversion
        
        driver.save_screenshot("xmon_step3_after_convert.png")
        
        # Check if we're still on the main page
        current_url = driver.current_url
        print(f"   Current URL: {current_url}")
        
        if '/login' in current_url:
            print("   ERROR: Redirected to login page. Trying again...")
            driver.get("https://xmon.mn")
            time.sleep(3)
            
            # Try again with the button
            cyrillic_input = driver.find_elements(By.TAG_NAME, "textarea")[0]
            cyrillic_input.click()
            cyrillic_input.clear()
            cyrillic_input.send_keys(test_text)
            time.sleep(1)
            
            # Find button with specific text
            all_buttons = driver.find_elements(By.TAG_NAME, "button")
            convert_button = None
            
            for btn in all_buttons:
                try:
                    btn_text = btn.text
                    # Look for button with conversion text or icon
                    if btn.is_displayed() and len(btn_text) > 5:  # Longer text = likely the convert button
                        classes = btn.get_attribute('class')
                        if 'primary' in classes.lower() or 'bg-primary' in classes:
                            convert_button = btn
                            print(f"   Found button with primary styling")
                            break
                except:
                    continue
            
            if convert_button:
                convert_button.click()
                time.sleep(3)
                driver.save_screenshot("xmon_step3_after_convert.png")
        
        # Extract the result from the right textarea
        print("\n6. Extracting conversion result...")
        textareas = driver.find_elements(By.TAG_NAME, "textarea")
        
        result_text = None
        for i, ta in enumerate(textareas):
            if ta.is_displayed():
                text = ta.text or ta.get_attribute('value') or ''
                if text and text != test_text:
                    result_text = text
                    print(f"   Found result in textarea #{i+1}")
                    break
        
        if result_text:
            print(f"   Conversion successful!")
            with open('xmon_conversion_result.txt', 'w', encoding='utf-8') as f:
                f.write(f"Input (Cyrillic): {test_text}\n")
                f.write(f"Output (Traditional Mongolian): {result_text}\n")
            print("   Result saved to xmon_conversion_result.txt")
        else:
            print("   No result found - checking all textareas:")
            for i, ta in enumerate(textareas):
                if ta.is_displayed():
                    text = ta.text or ta.get_attribute('value') or ''
                    print(f"   Textarea {i+1}: {text[:50]}")
        
        # Capture network logs
        print("\n7. Analyzing network requests...")
        logs = driver.get_log('performance')
        
        convert_endpoints = []
        for log in logs:
            try:
                message = json.loads(log['message'])
                if message['message']['method'] == 'Network.requestWillBeSent':
                    request = message['message']['params']['request']
                    url = request['url']
                    method = request['method']
                    
                    # Look for conversion API calls
                    if any(keyword in url.lower() for keyword in ['convert', 'translate', 'cyrillic', 'mongolian', 'text']):
                        api_info = {
                            'url': url,
                            'method': method,
                            'headers': request.get('headers', {})
                        }
                        if 'postData' in request:
                            api_info['body'] = request['postData']
                        convert_endpoints.append(api_info)
                        print(f"   Found conversion call: {method} {url}")
            except:
                continue
        
        if convert_endpoints:
            with open('xmon_convert_api_calls.json', 'w', encoding='utf-8') as f:
                json.dump(convert_endpoints, f, indent=2, ensure_ascii=False)
            print(f"   Saved {len(convert_endpoints)} conversion API calls")
        else:
            print("   No specific conversion API calls found - conversion might be client-side")
        
        print("\nDone! Check the screenshots and result files.")
        
    except Exception as e:
        print(f"\nERROR: {e}")
        import traceback
        traceback.print_exc()
        driver.save_screenshot("xmon_error.png")
    
    finally:
        time.sleep(2)
        driver.quit()

if __name__ == "__main__":
    explore_xmon_conversion()
