import fitz  # PyMuPDF
import re
import os

def extract_and_name_images(pdf_path, output_dir):
    # Create the output folder if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)
    
    # Open the PDF
    doc = fitz.open(pdf_path)
    
    print(f"Scanning {pdf_path}...")
    
    for page_num in range(len(doc)):
        page = doc[page_num]
        
        # 1. Extract text from the page to find the SKU
        text = page.get_text()
        
        # Regex to find "SKU: DR-XXXX" pattern
        sku_match = re.search(r'SKU:\s*([A-Z0-9-]+)', text, re.IGNORECASE)
        
        if sku_match:
            sku = sku_match.group(1).strip()
            
            # 2. Extract images from this specific page
            images = page.get_images(full=True)
            
            if images:
                # Grab the primary image on the page (usually the first one listed)
                xref = images[0][0]
                base_image = doc.extract_image(xref)
                image_bytes = base_image["image"]
                image_ext = base_image["ext"]
                
                # 3. Save the image using the SKU as the filename
                image_filename = f"{sku}.{image_ext}"
                image_path = os.path.join(output_dir, image_filename)
                
                with open(image_path, "wb") as img_file:
                    img_file.write(image_bytes)
                    
                print(f"Success: Saved {image_filename} (from Page {page_num + 1})")
            else:
                print(f"Warning: Found SKU {sku} on Page {page_num + 1}, but no image was detected.")

# Run the function
pdf_file_name = "Daily Rituals Lookbook-4.pdf"
output_folder_name = "SKU_Matched_Images"

extract_and_name_images(pdf_file_name, output_folder_name)
