# Automated HTML Image Gallery Generator (Python)

A lightweight **Python** utility that scans a local directory for supported image files and dynamically generates a responsive, browser-ready HTML image gallery (`gallery.html`) with clickable thumbnails.

## Features
* **Object-Oriented Design:** Encapsulates image metadata (`Image`) and HTML rendering (`ImageGallery`) into modular Python classes.
* **Automatic Directory Setup:** Automatically creates the `images/` target folder if it does not already exist.
* **Multi-Format Support:** Detects `.jpg`, `.jpeg`, `.png`, `.gif`, and `.webp` files using case-insensitive extension filtering.
* **Responsive Gallery Output:** Generates clean CSS Flexbox styling with clickable full-size image links and filename captions.

## How to Run
```bash
# 1. Run once to initialize the 'images/' folder (or create it manually)
python3 gallery_generator.py

# 2. Place your image files inside 'images/' and run again
python3 gallery_generator.py

# 3. Open the generated 'gallery.html' file in any web browser
```
