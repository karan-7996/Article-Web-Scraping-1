import os
import requests
from bs4 import BeautifulSoup
from datetime import datetime

print("🚀 Script started...")

# Folder setup
current_datetime = datetime.now()
folder_name = current_datetime.strftime('%H_%M_%d_%m_%Y')

main_directory = "Saved_Articles"
subdirectory_path = os.path.join(main_directory, folder_name)

os.makedirs(subdirectory_path, exist_ok=True)

# API URL
API_KEY = "3974bf75-2c35-40c7-9ab7-223fa48439ae"
url = f"https://content.guardianapis.com/technology/artificialintelligenceai?api-key={API_KEY}"

response = requests.get(url)
data = response.json()

web_urls = [item['webUrl'] for item in data['response']['results']]

# Function to save article
def save_content_to_file(url, folder, filename):
    try:
        res = requests.get(url)
        if res.status_code == 200:
            soup = BeautifulSoup(res.text, 'html.parser')

            with open(os.path.join(folder, filename), 'w', encoding='utf-8') as file:
                
                # Title
                title = soup.find('h1')
                if title:
                    file.write("Title: " + title.text + "\n\n")

                # Paragraphs
                for p in soup.find_all('p'):
                    text = p.get_text().strip()
                    if text:
                        file.write(text + "\n")

        else:
            print("❌ Failed:", url)

    except Exception as e:
        print("⚠ Error:", e)

# Loop
for index, article_url in enumerate(web_urls):
    filename = f'{index+1}_article.txt'
    save_content_to_file(article_url, subdirectory_path, filename)

print("✅ Done! Files saved in:", subdirectory_path)