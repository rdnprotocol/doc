"""
Script to explore xmon.mn conversion tool
"""
import time
import json
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import TimeoutException, NoSuchElementException

def explore_xmon():
    # Set up Chrome options
    options = webdriver.ChromeOptions()
    options.add_argument('--start-maximized')
    options.add_argument('--disable-blink-features=AutomationControlled')
    
    # Enable performance logging to capture network requests
    options.set_capability('goog:loggingPrefs', {'performance': 'ALL'})
    
    print("Starting browser...")
    driver = webdriver.Chrome(options=options)
    
    try:
        # Navigate to xmon.mn
        print("\n1. Navigating to https://xmon.mn...")
        driver.get("https://xmon.mn")
        time.sleep(3)  # Wait for page to load
        
        # Take initial screenshot
        print("2. Taking initial screenshot...")
        driver.save_screenshot("xmon_initial.png")
        print("   Saved: xmon_initial.png")
        
        # Print page title and URL (encode for Windows console)
        try:
            print(f"\n   Page title: {driver.title}")
        except UnicodeEncodeError:
            print(f"\n   Page title: [Mongolian characters - see screenshot]")
        print(f"   Current URL: {driver.current_url}")
        
        # Try to find text input area
        print("\n3. Looking for text input area...")
        
        # Common selectors for input fields
        input_selectors = [
            "textarea",
            "input[type='text']",
            "div[contenteditable='true']",
            "[placeholder*='текст']",
            "[placeholder*='text']",
            "textarea[class*='input']",
            "textarea[class*='Input']",
        ]
        
        text_input = None
        for selector in input_selectors:
            try:
                elements = driver.find_elements(By.CSS_SELECTOR, selector)
                if elements:
                    print(f"   Found {len(elements)} element(s) with selector: {selector}")
                    # Try to find a visible one
                    for elem in elements:
                        if elem.is_displayed():
                            text_input = elem
                            print(f"   Using visible element: {selector}")
                            break
                    if text_input:
                        break
            except Exception as e:
                continue
        
        if not text_input:
            print("   ERROR: Could not find text input!")
            print("\n   Available textareas and inputs:")
            all_inputs = driver.find_elements(By.TAG_NAME, "textarea") + driver.find_elements(By.TAG_NAME, "input")
            for i, inp in enumerate(all_inputs[:10]):  # Show first 10
                print(f"   {i+1}. Tag: {inp.tag_name}, Type: {inp.get_attribute('type')}, Visible: {inp.is_displayed()}")
            driver.save_screenshot("xmon_no_input.png")
            return
        
        # Type the test text
        print("\n4. Typing Cyrillic text into input...")
        text_input.click()
        time.sleep(0.5)
        text_input.clear()
        test_text = "сайн байна уу"
        text_input.send_keys(test_text)
        time.sleep(1)
        
        driver.save_screenshot("xmon_typed_text.png")
        print("   Saved: xmon_typed_text.png")
        
        # Look for convert/translate button
        print("\n5. Looking for convert button...")
        button_selectors = [
            "button[type='submit']",
            "button:contains('хөрвүүлэх')",
            "button:contains('convert')",
            "button:contains('Хөрвүүлэх')",
            "button[class*='convert']",
            "button[class*='Convert']",
            "button[class*='translate']",
            "[role='button']",
        ]
        
        convert_button = None
        for selector in button_selectors:
            try:
                if ':contains' in selector:
                    # Use XPath for text search
                    text = selector.split("'")[1]
                    xpath = f"//button[contains(text(), '{text}')]"
                    elements = driver.find_elements(By.XPATH, xpath)
                else:
                    elements = driver.find_elements(By.CSS_SELECTOR, selector)
                
                if elements:
                    print(f"   Found {len(elements)} button(s) with selector: {selector}")
                    for elem in elements:
                        if elem.is_displayed():
                            convert_button = elem
                            try:
                                print(f"   Using button: {elem.text[:50]}")
                            except UnicodeEncodeError:
                                print(f"   Using button: [Mongolian text]")
                            break
                    if convert_button:
                        break
            except Exception as e:
                continue
        
        if not convert_button:
            print("   Trying to find any visible button...")
            all_buttons = driver.find_elements(By.TAG_NAME, "button")
            visible_buttons = [btn for btn in all_buttons if btn.is_displayed()]
            print(f"   Found {len(visible_buttons)} visible buttons")
            for i, btn in enumerate(visible_buttons[:5]):
                try:
                    print(f"   {i+1}. Text: '{btn.text}', Class: {btn.get_attribute('class')}")
                except UnicodeEncodeError:
                    print(f"   {i+1}. Text: [Mongolian], Class: {btn.get_attribute('class')}")
            
            if visible_buttons:
                convert_button = visible_buttons[0]
                try:
                    print(f"   Using first visible button: '{convert_button.text}'")
                except UnicodeEncodeError:
                    print(f"   Using first visible button: [Mongolian text]")
        
        # Start capturing network logs before clicking
        print("\n6. Clicking convert button...")
        if convert_button:
            # Clear previous logs
            driver.execute_cdp_cmd('Network.enable', {})
            
            convert_button.click()
            time.sleep(2)  # Wait for conversion
            
            driver.save_screenshot("xmon_after_convert.png")
            print("   Saved: xmon_after_convert.png")
            
            # Check if URL changed
            new_url = driver.current_url
            print(f"\n   URL after conversion: {new_url}")
            
            # Try to find the result
            print("\n7. Looking for conversion result...")
            result_selectors = [
                "textarea",  # Look for all textareas
                "div[class*='result']",
                "div[class*='output']",
                "pre",
                "code",
            ]
            
            for selector in result_selectors:
                try:
                    elements = driver.find_elements(By.CSS_SELECTOR, selector)
                    for elem in elements:
                        try:
                            elem_text = elem.text or elem.get_attribute('value') or ''
                            if elem.is_displayed() and elem_text and 'сайн' not in elem_text.lower():
                                result_text = elem_text[:200]
                                print(f"   Found result: {result_text}")
                                # Also save to file
                                with open('xmon_result.txt', 'w', encoding='utf-8') as f:
                                    f.write(f"Input: сайн байна уу\n")
                                    f.write(f"Output: {elem_text}\n")
                        except UnicodeEncodeError:
                            print(f"   Found result (saved to xmon_result.txt - Unicode text)")
                            elem_text = elem.text or elem.get_attribute('value') or ''
                            with open('xmon_result.txt', 'w', encoding='utf-8') as f:
                                f.write(f"Input: сайн байна уу\n")
                                f.write(f"Output: {elem_text}\n")
                except:
                    continue
        
        # Capture network logs
        print("\n8. Analyzing network requests...")
        logs = driver.get_log('performance')
        api_endpoints = []
        
        for log in logs:
            try:
                message = json.loads(log['message'])
                if message['message']['method'] == 'Network.requestWillBeSent':
                    request = message['message']['params']['request']
                    url = request['url']
                    method = request['method']
                    
                    # Filter for potential API calls
                    if 'api' in url.lower() or 'convert' in url.lower() or method == 'POST':
                        api_info = {
                            'url': url,
                            'method': method,
                            'headers': request.get('headers', {})
                        }
                        if 'postData' in request:
                            api_info['body'] = request['postData']
                        api_endpoints.append(api_info)
                        print(f"   Found API call: {method} {url}")
            except Exception as e:
                continue
        
        # Save API endpoints to file
        if api_endpoints:
            with open('xmon_api_endpoints.json', 'w', encoding='utf-8') as f:
                json.dump(api_endpoints, f, indent=2, ensure_ascii=False)
            print(f"\n   Saved {len(api_endpoints)} API endpoints to xmon_api_endpoints.json")
        
        # Try alternative URLs
        print("\n9. Testing alternative URLs...")
        test_urls = [
            "https://xmon.mn/api/v1/convert",
            "https://xmon.mn/api/v1/converter",
            "https://xmon.mn/convert",
        ]
        
        for url in test_urls:
            try:
                driver.get(url)
                time.sleep(1)
                page_source = driver.page_source[:500]
                print(f"   {url}: Status OK, Content: {page_source[:100]}...")
            except Exception as e:
                print(f"   {url}: Error - {str(e)[:100]}")
        
        print("\n✓ Exploration complete!")
        
    except Exception as e:
        print(f"\nERROR: {e}")
        import traceback
        traceback.print_exc()
        driver.save_screenshot("xmon_error.png")
    
    finally:
        print("\nClosing browser...")
        time.sleep(2)
        driver.quit()

if __name__ == "__main__":
    explore_xmon()
