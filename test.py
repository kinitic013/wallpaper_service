import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import os

# Set the target URL
url = 'https://www.ghibli.jp/works/marnie/'  # Replace with your target

# Define a User-Agent header to mimic a real browser
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.36'
}

# Send a GET request to the URL with headers
response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, 'html.parser')

# Create a folder to save the images
os.makedirs('script_downloaded_images', exist_ok=True)

# Find all image tags
img_tags = soup.find_all('img')

# Loop over each image tag
for img in img_tags:
    img_url = img.get('src')
    srcset = img.get('srcset')  # Check if srcset is available

    # If srcset exists, get the highest resolution image
    if srcset:
        srcset_urls = [url.split(' ')[0] for url in srcset.split(',')]
        img_url = srcset_urls[-1]  # Select the highest resolution URL
    if not img_url:
        continue
    
    # Convert relative URLs to absolute
    img_url = urljoin(url, img_url)
    
    # Get the image content
    try:
        img_data = requests.get(img_url, headers=headers).content
    except requests.exceptions.RequestException:
        continue  # Skip broken links

    # Extract image file name
    filename = os.path.basename(img_url.split('?')[0])  # Removes query params

    # Save the image
    with open(f'script_downloaded_images/{filename}', 'wb') as f:
        f.write(img_data)
        print(f"Downloaded: {filename}")
