import sqlite3
import requests
import os
from urllib.parse import urlparse
from tqdm import tqdm

# --- Configuration ---
DB_PATH = 'mediplast_final.db'  # The database file created by your scraper
IMAGE_DIR = 'downloaded_images' # The folder where images will be saved

def sanitize_filename(name):
    """Removes characters that are invalid in filenames."""
    return "".join(c for c in name if c.isalnum() or c in ('-', '_')).rstrip()

def download_images():
    """
    Connects to the SQLite database, fetches product image URLs, and downloads
    them into a local directory with a unique, referenceable filename.
    """
    # 1. Create the output directory if it doesn't exist
    if not os.path.exists(IMAGE_DIR):
        os.makedirs(IMAGE_DIR)
        print(f"Created directory: {IMAGE_DIR}")

    # 2. Connect to the database and fetch the data
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        # Select only the rows that have a valid image_url
        cursor.execute("SELECT article_no, lang, image_url FROM products WHERE image_url IS NOT NULL AND image_url != ''")
        products_to_download = cursor.fetchall()
        conn.close()
    except sqlite3.OperationalError:
        print(f"Error: Database file not found at '{DB_PATH}'. Make sure it's in the same directory.")
        return

    if not products_to_download:
        print("No image URLs found in the database.")
        return

    print(f"Found {len(products_to_download)} images to potentially download.")

    # 3. Loop through products and download images
    for article_no, lang, image_url in tqdm(products_to_download, desc="Downloading Images"):
        try:
            # Construct a unique, referenceable filename
            # e.g., "70573_sv.jpg"
            path = urlparse(image_url).path
            extension = os.path.splitext(path)[1]
            if not extension:
                extension = '.jpg'  # Default to .jpg if no extension found

            safe_article_no = sanitize_filename(article_no)
            filename = f"{safe_article_no}_{lang}{extension}"
            filepath = os.path.join(IMAGE_DIR, filename)

            # 4. Efficiently skip files that already exist
            if os.path.exists(filepath):
                continue

            # 5. Download the image
            response = requests.get(image_url, timeout=15)
            # Raise an error for bad status codes (like 404)
            response.raise_for_status()

            with open(filepath, 'wb') as f:
                f.write(response.content)

        except requests.exceptions.RequestException as e:
            # Use tqdm.write to avoid messing up the progress bar
            tqdm.write(f"Failed to download {image_url}: {e}")
        except Exception as e:
            tqdm.write(f"An unexpected error occurred for {article_no}: {e}")

    print("\nDownload process complete.")
    print(f"All images are saved in the '{IMAGE_DIR}' folder.")

if __name__ == "__main__":
    download_images()