import os
from PIL import Image, ImageDraw, ImageFont

frames_dir = "frames"
if not os.path.exists(frames_dir):
    os.makedirs(frames_dir)

width, height = 1920, 1080
total_frames = 192

print(f"Generating {total_frames} placeholder frames...")

# We will create a simple animation: a dark background with a golden circle growing and moving
for i in range(total_frames):
    img = Image.new('RGB', (width, height), color=(28, 26, 23)) # #1C1A17
    d = ImageDraw.Draw(img)
    
    # Progress 0.0 to 1.0
    progress = i / (total_frames - 1)
    
    # Circle radius growing
    radius = 100 + (progress * 400)
    
    # Center position moving down
    x = width / 2
    y = height / 2 + (progress * 200) - 100
    
    d.ellipse([x - radius, y - radius, x + radius, y + radius], fill=(201, 169, 110)) # #C9A96E
    
    # Text
    # No custom font loaded, just default
    d.text((50, 50), f"Frame {i+1}/{total_frames}", fill=(255, 255, 255))

    filename = f"frame-{str(i+1).zfill(4)}.webp"
    filepath = os.path.join(frames_dir, filename)
    img.save(filepath, 'WEBP')

print("Frames generated successfully.")
