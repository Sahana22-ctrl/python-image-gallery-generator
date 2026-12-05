#!/usr/bin/env python3

import os

# Extended supported image extensions
SUPPORTED_EXTENSIONS = (".jpg", ".jpeg", ".png", ".gif", ".webp")

class Image:
    def __init__(self, filename, filepath, width, height, alt_text):
        self.filename = filename
        self.filepath = filepath
        self.width = width
        self.height = height
        self.alt_text = alt_text

class ImageGallery:
    def __init__(self, title, images):
        self.title = title
        self.images = images

    def generate_html(self):
        html = f"""<html>
<head>
    <title>{self.title}</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            padding: 20px;
        }}
        h1 {{
            text-align: center;
        }}
        .gallery {{
            display: flex;
            flex-wrap: wrap;
            gap: 20px;
            justify-content: center;
        }}
        figure {{
            margin: 0;
            text-align: center;
        }}
        img {{
            border: 1px solid #ccc;
            border-radius: 8px;
            cursor: pointer;
        }}
        figcaption {{
            margin-top: 8px;
            font-size: 14px;
            color: #333;
        }}
    </style>
</head>
<body>
    <h1>{self.title}</h1>
    <div class="gallery">
"""
        for image in self.images:
            html += f"""
        <figure>
            <a href="{image.filepath}" target="_blank">
                <img src="{image.filepath}" width="{image.width}" height="{image.height}" alt="{image.alt_text}">
            </a>
            <figcaption>{image.filename}</figcaption>
        </figure>
"""
        html += """
    </div>
</body>
</html>
"""
        return html

def get_images(directory):
    images = []
    for filename in os.listdir(directory):
        if filename.lower().endswith(SUPPORTED_EXTENSIONS):
            filepath = os.path.join(directory, filename)
            image = Image(filename, filepath, 200, 200, filename)
            images.append(image)
    return images

def main():
    directory = "images"
    if not os.path.exists(directory):
        os.makedirs(directory)
        print(f"Directory '{directory}' created. Please add images to it and run the script again.")
    else:
        images = get_images(directory)
        if not images:
            print(f"No images found in '{directory}' directory. Please add images and run the script again.")
        else:
            gallery = ImageGallery("Image Gallery", images)
            html = gallery.generate_html()
            with open("gallery.html", "w") as f:
                f.write(html)
            print("Image gallery generated successfully as 'gallery.html'!")

if __name__ == "__main__":
    main()

              
