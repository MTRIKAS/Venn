import requests
from PIL import Image
from io import BytesIO

def fetch_profile_image(username):
    """Download public profile picture (if available)"""
    url = f"https://www.instagram.com/{username}/?__a=1"
    headers = {"User-Agent": "Mozilla/5.0"}
    try:
        r = requests.get(url, headers=headers)
        data = r.json()
        img_url = data['graphql']['user']['profile_pic_url_hd']
        img = Image.open(BytesIO(requests.get(img_url).content))
        return img
    except Exception as e:
        print(f"Image fetch failed: {e}")
        return None
