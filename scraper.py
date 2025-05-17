from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import pandas as pd
import time
import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def check_chrome_installation():
    """Check if Chrome is installed and return its path"""
    if sys.platform == "win32":
        chrome_paths = [
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
            os.path.expanduser(r"~\AppData\Local\Google\Chrome\Application\chrome.exe")
        ]
    elif sys.platform == "darwin":  # macOS
        chrome_paths = [
            "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
        ]
    else:  # Linux
        chrome_paths = [
            "/usr/bin/google-chrome",
            "/usr/bin/google-chrome-stable"
        ]
    
    for path in chrome_paths:
        if os.path.exists(path):
            return path
    return None

def get_chrome_driver():
    chrome_options = webdriver.ChromeOptions()
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--disable-extensions")
    chrome_options.add_argument("--disable-software-rasterizer")
    
    # Check Chrome installation
    chrome_path = check_chrome_installation()
    if not chrome_path:
        raise Exception(
            "Chrome is not installed or not found in common locations. "
            "Please install Google Chrome and try again."
        )
    
    try:
        # Set Chrome binary location
        chrome_options.binary_location = chrome_path
        
        # Try to use ChromeDriverManager
        driver = webdriver.Chrome(
            executable_path=ChromeDriverManager().install(),
            options=chrome_options
        )
        return driver
    except Exception as e:
        print(f"Error initializing Chrome driver: {str(e)}")
        try:
            # Fallback to direct Chrome initialization
            driver = webdriver.Chrome(options=chrome_options)
            return driver
        except Exception as e:
            print(f"Error with direct Chrome initialization: {str(e)}")
            raise Exception(
                "Failed to initialize Chrome driver. "
                "Please make sure Chrome is installed and up to date. "
                f"Error details: {str(e)}"
            )

def scrape_page(driver):
    all_data = []
    # Scroll by smaller height increments
    scroll_increment = 400  # pixels
    last_height = driver.execute_script("return document.body.scrollHeight")
    while True:
        driver.execute_script(f"window.scrollBy(0, {scroll_increment});")
        time.sleep(5)  # Wait for new elements to load

        new_height = driver.execute_script("return document.body.scrollHeight")
        if new_height == last_height:
            break
        last_height = new_height

    # Extract page source
    page_source = driver.page_source

    # Parse HTML with BeautifulSoup
    soup = BeautifulSoup(page_source, 'html.parser')
    product_elements = soup.find_all('div', class_='css-5wh65g')

    for product in product_elements:
        try:
            product_name = product.find('span', class_='OWkG6oHwAppMn1hIBsC3pQ==').text
            product_price = product.find('div', class_='_8cR53N0JqdRc+mQCckhS0g== Phc0SDQ0Yjt43vf3XuwYOg==').text
            product_rating = product.find('span', class_='nBBbPk9MrELbIUbobepKbQ==').text

            all_data.append({
                "product_name": product_name,
                "product_price": product_price,
                "product_rating": product_rating,
            })
        except Exception as e:
            print(f"Error extracting product data: {e}")
            continue

    return all_data

def scrape_tokopedia(url=None, max_pages=None):
    """
    Scrape products from Tokopedia
    :param url: Optional URL to scrape. If not provided, uses DEFAULT_SEARCH_URL from .env
    :param max_pages: Optional number of pages to scrape. If not provided, uses DEFAULT_MAX_PAGES from .env
    :return: DataFrame containing scraped data
    """
    url = url or os.getenv('DEFAULT_SEARCH_URL')
    max_pages = max_pages or int(os.getenv('DEFAULT_MAX_PAGES', 5))
    
    driver = get_chrome_driver()
    all_data = []
    try:
        driver.get(url)
        print(f"Scraping url: {url}")

        current_page = 1
        while current_page <= max_pages:
            all_data.extend(scrape_page(driver))

            # Find and click the next page button
            try:
                next_button = driver.find_element(By.CSS_SELECTOR, 'button[aria-label="Laman berikutnya"]')
                next_button.click()
                time.sleep(4)  # Wait for the next page to load
                current_page += 1
            except Exception as e:
                print("No more pages or error clicking next page button:", e)
                break

        return pd.DataFrame(all_data)
    except Exception as e:
        print(f"Error: {e}")
        return None
    finally:
        driver.quit()

if __name__ == "__main__":
    # Example usage when run directly
    df = scrape_tokopedia()
    if df is not None:
        print(df.head())
        df.to_csv("tokopedia_products.csv", index=False)
    else:
        print("Failed to scrape product details.")