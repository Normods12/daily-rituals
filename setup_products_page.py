import os
import re

index_path = '/Users/saikiran/Documents/Daily-rituals/index.html'
products_path = '/Users/saikiran/Documents/Daily-rituals/products.html'

with open(index_path, 'r') as f:
    html = f.read()

# 1. Update index.html
# Add View All Products button
if 'href="products.html"' not in html:
    html = html.replace('    </div>\\n  </section>\\n\\n  <!-- 5.5 SECOND FRAME SCRUB -->', 
                        '    </div>\\n    <div style="text-align: center; margin-top: 4rem;" class="gsap-reveal">\\n      <a href="products.html" class="btn btn-filled">View All Products</a>\\n    </div>\\n  </section>\\n\\n  <!-- 5.5 SECOND FRAME SCRUB -->')

# Limit products loop to first 4
if 'products.forEach(' in html:
    html = html.replace('products.forEach((prod, i) => {', 'products.slice(0, 4).forEach((prod, i) => {')

with open(index_path, 'w') as f:
    f.write(html)

# 2. Create products.html
# We'll take the base of index.html, remove hero sections and other non-collection sections,
# keep the products grid, but render ALL products. We will also add the WhatsApp button to the cards.

# Extract the JSON data from index.html to reuse it
json_match = re.search(r'const productsDataStr = String\.raw`(\[.*?\])`;', html, re.DOTALL)
products_data_str = json_match.group(1) if json_match else "[]"

products_html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Our Collection - Daily Rituals</title>
  
  <meta name="description" content="Explore the full collection of premium Indian kitchenware.">
  
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;0,600;0,700;1,300;1,400;1,500;1,600;1,700&family=DM+Sans:ital,wght@0,400;0,500;0,700;1,400&display=swap" rel="stylesheet">
  
  <style>
    :root {{
      --bg: #F5F0E8;
      --text: #1C1A17;
      --accent: #C9A96E;
      --secondary: #8B5E3C;
      --font-heading: 'Cormorant Garamond', serif;
      --font-body: 'DM Sans', sans-serif;
    }}

    * {{ box-sizing: border-box; margin: 0; padding: 0; }}

    html, body {{
      background-color: var(--bg);
      color: var(--text);
      font-family: var(--font-body);
      overflow-x: hidden;
      -webkit-font-smoothing: antialiased;
    }}

    h1, h2, h3, h4, h5, h6, .font-heading {{ font-family: var(--font-heading); font-weight: 400; }}
    a {{ text-decoration: none; color: inherit; }}

    nav {{
      position: fixed; top: 0; left: 0; width: 100%; padding: 1.5rem 3rem;
      display: flex; justify-content: space-between; align-items: center;
      z-index: 100; border-bottom: 1px solid var(--accent);
      background-color: rgba(245, 240, 232, 0.95);
      backdrop-filter: blur(10px);
    }}
    .nav-logo {{ font-size: 2rem; font-family: var(--font-heading); }}
    .nav-link {{ font-size: 1rem; text-transform: uppercase; letter-spacing: 0.1em; transition: color 0.3s; }}
    .nav-link:hover {{ color: var(--accent); }}

    .page-header {{
      padding: 12rem 2rem 4rem;
      text-align: center;
    }}
    .page-header h1 {{ font-size: 4rem; font-style: italic; margin-bottom: 1rem; }}
    .page-header p {{ color: #666; letter-spacing: 0.1em; text-transform: uppercase; }}

    .products-section {{ padding: 2rem; max-width: 1200px; margin: 0 auto 8rem; }}
    .products-grid {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 3rem 2rem; }}
    @media (max-width: 900px) {{ .products-grid {{ grid-template-columns: repeat(2, 1fr); }} }}
    @media (max-width: 600px) {{ .products-grid {{ grid-template-columns: 1fr; }} }}

    .product-card {{ cursor: pointer; display: flex; flex-direction: column; }}
    .product-image {{
      aspect-ratio: 4 / 5; background-color: #EDE8DF; margin-bottom: 1.5rem;
      box-shadow: 0 4px 20px rgba(0,0,0,0.03); transition: transform 0.4s ease, box-shadow 0.4s ease;
      display: flex; align-items: center; justify-content: center;
      overflow: hidden; border-radius: 4px;
    }}
    .product-image img {{ width: 100%; height: 100%; object-fit: contain; mix-blend-mode: multiply; transition: transform 0.4s ease; }}
    .product-card:hover .product-image img {{ transform: scale(1.05); }}
    .product-card:hover .product-image {{ box-shadow: 0 12px 30px rgba(0,0,0,0.06); }}

    .product-title {{ font-family: var(--font-heading); font-size: 1.5rem; margin-bottom: 0.5rem; }}
    .product-desc {{ font-size: 0.9rem; color: #666; margin-bottom: 1rem; line-height: 1.4; flex-grow: 1; }}
    .product-price {{ color: var(--accent); font-weight: 500; margin-bottom: 1.5rem; }}

    .btn {{
      display: inline-block; padding: 1rem 2.5rem; border: 1px solid var(--accent);
      color: white; text-transform: uppercase; letter-spacing: 0.1em; font-size: 14px;
      transition: all 0.4s ease; background: transparent; cursor: pointer; text-align: center;
    }}
    .btn-filled {{ background: var(--accent); color: white; border: 1px solid var(--accent); }}
    .btn-filled:hover {{ background: transparent; color: var(--accent); }}
    .btn-whatsapp {{ background: #25D366; border-color: #25D366; color: white; width: 100%; padding: 0.8rem 1rem; }}
    .btn-whatsapp:hover {{ background: transparent; color: #25D366; }}

    footer {{ background-color: var(--text); color: white; padding: 6rem 2rem 2rem; text-align: center; }}
    .footer-brand {{ font-size: 3rem; font-family: var(--font-heading); margin-bottom: 1rem; }}
    .footer-tagline {{ color: rgba(255,255,255,0.5); margin-bottom: 4rem; letter-spacing: 0.1em; text-transform: uppercase; font-size: 0.8rem; }}
    .footer-bottom {{ border-top: 1px solid rgba(255,255,255,0.1); padding-top: 2rem; font-size: 0.9rem; color: rgba(255,255,255,0.5); }}

    .gsap-reveal {{ opacity: 0; transform: translateY(50px); }}
    
    /* PRODUCT MODAL */
    .product-modal-overlay {{
      position: fixed; top: 0; left: 0; width: 100vw; height: 100vh;
      background: rgba(28, 26, 23, 0.8); backdrop-filter: blur(8px);
      z-index: 1000; display: flex; justify-content: flex-end; opacity: 0;
      pointer-events: none; transition: opacity 0.4s ease;
    }}
    .product-modal-overlay.active {{ opacity: 1; pointer-events: auto; }}
    .product-modal-content {{
      width: 100%; max-width: 600px; height: 100vh; background: var(--bg);
      padding: 4rem 3rem; transform: translateX(100%);
      transition: transform 0.5s cubic-bezier(0.16, 1, 0.3, 1);
      overflow-y: auto; position: relative;
    }}
    @media (max-width: 600px) {{ .product-modal-content {{ padding: 4rem 1.5rem; }} }}
    .product-modal-overlay.active .product-modal-content {{ transform: translateX(0); }}

    .close-modal-btn {{ position: absolute; top: 1rem; right: 1.5rem; background: transparent; border: none; font-size: 2.5rem; cursor: pointer; color: var(--text); transition: color 0.3s; }}
    .close-modal-btn:hover {{ color: var(--accent); }}

    .modal-grid {{ display: flex; flex-direction: column; gap: 2rem; }}
    .modal-image-container {{ width: 100%; aspect-ratio: 4/5; background: #EDE8DF; display: flex; align-items: center; justify-content: center; border-radius: 4px; overflow: hidden; }}
    .modal-image-container img {{ width: 100%; height: 100%; object-fit: contain; mix-blend-mode: multiply; }}

    .modal-sku {{ font-size: 0.8rem; letter-spacing: 0.1em; color: var(--secondary); text-transform: uppercase; margin-bottom: 0.5rem; }}
    .modal-title {{ font-size: 2.5rem; line-height: 1.1; margin-bottom: 1rem; font-style: italic; }}
    .modal-price {{ font-size: 1.25rem; color: var(--accent); margin-bottom: 2rem; font-weight: 500; }}
    .modal-desc {{ line-height: 1.6; color: #4A4641; margin-bottom: 2rem; }}

    .modal-specs {{ border-top: 1px solid rgba(0,0,0,0.1); border-bottom: 1px solid rgba(0,0,0,0.1); padding: 1.5rem 0; margin-bottom: 2rem; font-size: 0.9rem; }}
    .spec-row {{ display: flex; justify-content: space-between; margin-bottom: 0.5rem; }}

    .modal-features-container strong {{ display: block; margin-bottom: 1rem; font-size: 1.1rem;}}
    #modal-features {{ list-style: none; }}
    #modal-features li {{ position: relative; padding-left: 1.5rem; margin-bottom: 0.8rem; font-size: 0.9rem; color: #4A4641; }}
    #modal-features li::before {{ content: ''; position: absolute; left: 0; top: 6px; width: 6px; height: 6px; background: var(--accent); border-radius: 50%; }}

  </style>
</head>
<body>

  <nav id="navbar">
    <div class="nav-logo"><a href="index.html">Daily Rituals</a></div>
    <a href="index.html" class="nav-link font-heading" style="font-style: italic;">Back to Home</a>
  </nav>

  <div class="page-header gsap-reveal">
    <h1>Our Full Collection</h1>
    <p>Handcrafted Essentials for the Modern Kitchen</p>
  </div>

  <section class="products-section">
    <div class="products-grid">
      <!-- Generated via JS -->
    </div>
  </section>

  <!-- PRODUCT MODAL -->
  <div class="product-modal-overlay" id="product-modal">
    <div class="product-modal-content">
      <button class="close-modal-btn" id="close-modal">&times;</button>
      <div class="modal-grid">
        <div class="modal-image-container">
          <img src="" alt="Product Image" id="modal-image" />
        </div>
        <div class="modal-info">
          <p class="modal-sku" id="modal-sku">SKU: DR-000</p>
          <h2 class="modal-title font-heading" id="modal-title">Product Name</h2>
          <p class="modal-price" id="modal-price">₹0</p>
          <p class="modal-desc" id="modal-desc">Description</p>
          
          <div class="modal-specs">
            <div class="spec-row">
              <strong>Material:</strong> <span id="modal-material">Stainless Steel</span>
            </div>
            <div class="spec-row">
              <strong>Dimensions:</strong> <span id="modal-dimensions">N/A</span>
            </div>
          </div>

          <div class="modal-features-container">
            <strong>Features:</strong>
            <ul id="modal-features">
            </ul>
          </div>
          
          <a href="#" class="btn btn-whatsapp" id="modal-whatsapp" target="_blank" style="margin-top: 2rem;">Contact Us via WhatsApp</a>
        </div>
      </div>
    </div>
  </div>

  <footer>
    <div class="footer-brand">Daily Rituals™</div>
    <div class="footer-tagline">Where Beauty Meets Utility</div>
    <div class="footer-bottom">
      © 2025 Daily Rituals. Premium Home Essentials.
    </div>
  </footer>

  <script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.2/gsap.min.js"></script>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.2/ScrollTrigger.min.js"></script>
  <script src="https://unpkg.com/@studio-freight/lenis@1.0.32/dist/lenis.min.js"></script>

  <script>
    const productsDataStr = String.raw`{products_data_str}`;
    const products = JSON.parse(productsDataStr);

    // Lenis Smooth Scroll
    const lenis = new Lenis({{
      duration: 1.2,
      easing: (t) => Math.min(1, 1.001 - Math.pow(2, -10 * t)),
      smooth: true,
    }});
    function raf(time) {{ lenis.raf(time); requestAnimationFrame(raf); }}
    requestAnimationFrame(raf);

    // Reveal
    gsap.registerPlugin(ScrollTrigger);
    gsap.utils.toArray('.gsap-reveal').forEach(elem => {{
      gsap.fromTo(elem, {{ y: 50, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.8, ease: "power2.out", once: true }});
    }});

    // Modal Logic
    const modalOverlay = document.getElementById('product-modal');
    const btnCloseModal = document.getElementById('close-modal');

    function openModal(prod) {{
      document.getElementById('modal-sku').innerText = 'SKU: ' + prod.sku;
      document.getElementById('modal-title').innerText = prod.product_name;
      document.getElementById('modal-price').innerText = '₹' + prod.price;
      document.getElementById('modal-desc').innerText = prod.description;
      document.getElementById('modal-material').innerText = prod.material;
      document.getElementById('modal-dimensions').innerText = prod.dimensions;
      
      const featuresList = document.getElementById('modal-features');
      featuresList.innerHTML = '';
      const featuresArray = prod.features.split(',');
      featuresArray.forEach(f => {{
        if(f.trim().length > 0) {{
            let li = document.createElement('li');
            li.innerText = f.trim();
            featuresList.appendChild(li);
        }}
      }});
      
      const imgElem = document.getElementById('modal-image');
      const skuClean = prod.sku.trim();
      imgElem.src = `./SKU_Matched_Images/${{skuClean}}.png`;
      imgElem.onerror = () => {{ imgElem.src = './products-image/1.png'; }};

      // WhatsApp link formatting
      const waMessage = encodeURIComponent(`Hi, I am interested in ${{prod.product_name}} (SKU: ${{prod.sku}}). Can you share more details?`);
      document.getElementById('modal-whatsapp').href = `https://wa.me/?text=${{waMessage}}`;

      modalOverlay.classList.add('active');
      lenis.stop();
    }}

    btnCloseModal.addEventListener('click', () => {{ modalOverlay.classList.remove('active'); lenis.start(); }});
    modalOverlay.addEventListener('click', (e) => {{
        if(e.target === modalOverlay) {{ modalOverlay.classList.remove('active'); lenis.start(); }}
    }});

    // Grid Rendering
    const productsGrid = document.querySelector('.products-grid');
    products.forEach((prod, i) => {{
      const card = document.createElement('div');
      card.className = 'product-card gsap-reveal-product';
      
      const skuClean = prod.sku.trim();
      const imgPath = `./SKU_Matched_Images/${{skuClean}}.png`;
      const waMessage = encodeURIComponent(`Hi, I am interested in ${{prod.product_name}} (SKU: ${{prod.sku}}). Can you share more details?`);
      
      card.innerHTML = `
        <div class="product-image">
            <img src="${{imgPath}}" alt="${{prod.product_name}}" onerror="this.src='./products-image/1.png'"/>
        </div>
        <h3 class="product-title">${{prod.product_name}}</h3>
        <p class="product-desc">${{prod.description}}</p>
        <p class="product-price">₹${{prod.price}}</p>
        <div style="margin-top: auto; display: flex; gap: 10px;">
            <button class="btn btn-filled" style="flex: 1;" onclick="event.stopPropagation(); openModal(${{JSON.stringify(prod).replace(/"/g, '&quot;')}})">Details</button>
            <a href="https://wa.me/?text=${{waMessage}}" target="_blank" class="btn btn-whatsapp" style="flex: 1;" onclick="event.stopPropagation();">Contact Us</a>
        </div>
      `;
      
      card.addEventListener('click', () => openModal(prod));
      productsGrid.appendChild(card);
    }});

    // Batch reveal cards
    ScrollTrigger.batch(".gsap-reveal-product", {{
      interval: 0.1,
      batchMax: 3,
      onEnter: batch => gsap.fromTo(batch, {{ opacity: 0, y: 50 }}, {{ opacity: 1, y: 0, stagger: 0.12, duration: 0.8, ease: "power2.out" }}),
      once: true
    }});

  </script>
</body>
</html>
"""

with open(products_path, 'w') as f:
    f.write(products_html_content)

