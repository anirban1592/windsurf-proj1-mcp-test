import requests
from bs4 import BeautifulSoup


def scrape_google():
    """
    Scrapes basic information from Google homepage.
    Note: Google has anti-scraping measures. This is for educational purposes only.
    """
    # URL to scrape
    url = 'https://www.google.com'
    
    # Headers to mimic a browser request
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    
    try:
        # Make the request
        response = requests.get(url, headers=headers)
        response.raise_for_status()  # Raise an exception for bad status codes
        
        # Parse the HTML content
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Extract the page title
        title = soup.title.string if soup.title else 'No title found'
        
        # Extract some meta information
        meta_description = soup.find('meta', attrs={'name': 'description'})
        description = meta_description['content'] if meta_description else 'No description found'
        
        # Print the scraped data
        print(f"Page Title: {title}")
        print(f"Meta Description: {description}")
        
        # You could extract more data here, like links, etc.
        # For example, get all links:
        links = soup.find_all('a', href=True)
        print(f"\nFound {len(links)} links on the page")
        
        return {
            'title': title,
            'description': description,
            'url': url
        }
        
    except requests.RequestException as e:
        print(f"Error occurred while scraping: {e}")
        return None


if __name__ == '__main__':
    print("Starting Google scraping...")
    result = scrape_google()
    if result:
        print("\nScraping completed successfully!")
    else:
        print("\nScraping failed.")
