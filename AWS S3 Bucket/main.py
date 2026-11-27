import cloudinary
import cloudinary.uploader
from cloudinary.utils import cloudinary_url

import utils.transport
import utils.session
# Configuration       
cloudinary.config( 
    cloud_name = "qjekidaj", 
    api_key = "145343978952537", 
    api_secret = "aJnJB5tlHfYfDeMHMAeVafb8n8k", # Click 'View API Keys' above to copy your API secret
    secure=True
)

# Upload an image
upload_result = cloudinary.uploader.upload("https://res.cloudinary.com/demo/image/upload/getting-started/shoes.jpg",
                                           public_id="shoes")
print(upload_result["secure_url"])

# Optimize delivery by resizing and applying auto-format and auto-quality
optimize_url, _ = cloudinary_url("shoes", fetch_format="auto", quality="auto")
print(optimize_url)

# Transform the image: auto-crop to square aspect_ratio
auto_crop_url, _ = cloudinary_url("shoes", width=500, height=500, crop="auto", gravity="auto")
print(auto_crop_url)