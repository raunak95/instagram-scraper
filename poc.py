import instaloader
from PIL import Image
import requests
from io import BytesIO
import json

example_url = 'https://www.instagram.com/p/DPGm139jQEv/'

L = instaloader.Instaloader()
# Uncomment and fill in your credentials if you need to login
# L.login('your_username', 'your_password')

shortcode = example_url.rstrip('/').split('/')[-1]
post = instaloader.Post.from_shortcode(L.context, shortcode)

profile_url = f"https://www.instagram.com/{post.owner_username}/"
filetype = "Video" if post.is_video else "Image"
image_url = post.url

# Get image dimensions for images only
image_dimensions = None
if not post.is_video:
    response = requests.get(image_url)
    img = Image.open(BytesIO(response.content))
    image_dimensions = img.size  # (width, height)
    # Save the image
    img.save('downloaded_image.jpg')

info = {
    'profile_url': profile_url,
    'post_url': example_url,
    'filetype': filetype,
    'image_url': image_url,
    'image_dimensions': image_dimensions
}

print(json.dumps(info, indent=2))

