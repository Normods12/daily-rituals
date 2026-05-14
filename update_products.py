import re
import json

raw_json = """
[
  {
    "product_name": "Lemon Squeezer Heavy Duty, Rose Gold [cite: 12]",
    "description": "A sculptural press, finished in rose-gold to elevate everyday prep. [cite: 12] Thoughtfully weighted and built to last, it blends daily function with quiet luxury-made to be seen, made to be used. [cite: 13]",
    "features": "Rose-Gold PVD Finish [cite: 15], Ergonomic grip [cite: 16], Maximum extraction [cite: 17], Rust-resistant [cite: 18]",
    "dimensions": "22 x 5.8 x 2.5 cm, 265g [cite: 19]",
    "material": "STAINLESS STEEL [cite: 20]",
    "price": "989 [cite: 21]",
    "sku": "DR-LSHRG [cite: 22]"
  },
  {
    "product_name": "Lemon Squeezer Heavy Duty, Gold [cite: 25]",
    "description": "Finished in radiant gold, this citrus press balances boldness with purpose. [cite: 25] Designed to endure and crafted to impress, it lends warmth, weight, and refinement to even the simplest kitchen ritual. [cite: 26]",
    "features": "Gold PVD Finish [cite: 28], Ergonomic grip [cite: 29], Maximum extraction [cite: 30], Rust-resistant [cite: 31]",
    "dimensions": "22 x 5.8 x 2.5 cm, 265g [cite: 32]",
    "material": "STAINLESS STEEL [cite: 33]",
    "price": "989 [cite: 34]",
    "sku": "DR-LSHG [cite: 35]"
  },
  {
    "product_name": "Squeezer Light, Rose Gold [cite: 37]",
    "description": "A streamlined silhouette, finished in rose-gold to bring elegance to everyday preparation. [cite: 38] Light in hand and refined in form, it offers a graceful take on a daily essential. [cite: 39]",
    "features": "Feather-light feel [cite: 41], Balanced leverage [cite: 42], Smooth press action [cite: 43], Easy rinse [cite: 44]",
    "dimensions": "20.5 x 6.5 x 3.2 cm, 120g [cite: 45]",
    "material": "STAINLESS STEEL [cite: 46]",
    "price": "448 [cite: 47]",
    "sku": "DR-LSLRG [cite: 48]"
  },
  {
    "product_name": "Squeezer Light, Gold [cite: 51]",
    "description": "Clean-lined and luminous, this gold toned citrus press carries ease in every curve. [cite: 52] With a lighter frame and sculptural polish, it lends quiet brilliance to the rhythm of daily prep. [cite: 53]",
    "features": "Feather-light feel [cite: 55], Balanced leverage [cite: 56], Smooth press action [cite: 57], Easy rinse [cite: 58]",
    "dimensions": "20.5 x 6.5 x 3.2 cm, 120g [cite: 59]",
    "material": "STAINLESS STEEL [cite: 60]",
    "price": "448 [cite: 61]",
    "sku": "DR-LSLG [cite: 62]"
  },
  {
    "product_name": "Tea Strainer Rose Gold [cite: 65]",
    "description": "Delicate in detail and warm in finish, this rose-gold tea strainer brings intention to the everyday pour. [cite: 66] With its fine mesh and sculpted frame, it filters with ease while elevating the ritual of tea. [cite: 67]",
    "features": "Fine mesh filter [cite: 69], Restable rim [cite: 70], Slim frame [cite: 71], Easy clean [cite: 72]",
    "dimensions": "22 x 8.5 x 5 cm, 49g [cite: 73]",
    "material": "STAINLESS STEEL [cite: 74]",
    "price": "441 [cite: 75]",
    "sku": "DR-TSRG [cite: 76]"
  },
  {
    "product_name": "Tea Strainer Gold [cite: 79]",
    "description": "Sculpted in gold, this tea strainer refines the act of pouring with quiet precision. [cite: 80] From morning chai to evening brews, it filters with ease bringing softness and shine to a daily kitchen ritual. [cite: 81]",
    "features": "Fine mesh filter [cite: 83], Restable rim [cite: 84], Slim frame [cite: 85], Easy clean [cite: 86]",
    "dimensions": "22 x 8.5 x 5 cm, 49g [cite: 87]",
    "material": "STAINLESS STEEL [cite: 88]",
    "price": "441 [cite: 89]",
    "sku": "DR-TSG [cite: 90]"
  },
  {
    "product_name": "Y - Shaped Peeler Rose Gold [cite: 93]",
    "description": "Streamlined in form and warm in finish, this rose-gold peeler brings grace to everyday prep. [cite: 93] With its sculpted handle and precise blade, it offers comfort, control, and a quiet upgrade to your kitchen ritual. [cite: 94]",
    "features": "Precision blade [cite: 96], Sculpted handle [cite: 97], One-stroke peel [cite: 98], Anti-slip grip [cite: 99]",
    "dimensions": "15 x 6 x 1.5 cm, 47g [cite: 100]",
    "material": "STAINLESS STEEL [cite: 101]",
    "price": "303 [cite: 102]",
    "sku": "DR-YPRG [cite: 103]"
  },
  {
    "product_name": "Y - Shaped Peeler Gold [cite: 106]",
    "description": "Sleek and purposeful, this gold-toned peeler blends clarity with character. [cite: 106] Designed to glide with ease, its sculpted shape turns a simple kitchen tool into a piece of lasting refinement. [cite: 107]",
    "features": "Precision blade [cite: 110], Sculpted handle [cite: 111], One-stroke peel [cite: 112], Anti-slip grip [cite: 113]",
    "dimensions": "15 x 6 x 1.5 cm, 47g [cite: 114]",
    "material": "STAINLESS STEEL [cite: 115]",
    "price": "303 [cite: 116]",
    "sku": "DR-YPG [cite: 117]"
  },
  {
    "product_name": "Straight Peeler Rose Gold [cite: 120]",
    "description": "Sleek and warm-toned, this rose-gold peeler blends precision with elegance. [cite: 121] Balanced for control and crafted for ease, it turns everyday prep into a refined ritual. [cite: 122]",
    "features": "Dual-Edge Blade [cite: 124], Easy to Clean [cite: 125], Ergonomic Grip [cite: 126], Anti-slip grip [cite: 127]",
    "dimensions": "19 x 2 x 2 cm, 41g [cite: 128]",
    "material": "STAINLESS STEEL [cite: 129]",
    "price": "303 [cite: 129]",
    "sku": "DR-YPG [cite: 130]"
  },
  {
    "product_name": "Whisk Small, Rose Gold [cite: 133]",
    "description": "Light in hand yet enduring in build, this rose-gold whisk blends elegance with efficiency. [cite: 134] From whipping cream to stirring sauces, it brings a graceful rhythm to everyday prep. [cite: 135]",
    "features": "Wire-loop head, Sculpted metal grip, Smooth Operation, Whips with control [cite: 137]",
    "dimensions": "29.8 x 6.8 x 6.8 cm, 72g [cite: 138]",
    "material": "STAINLESS STEEL [cite: 139]",
    "price": "320 [cite: 140]",
    "sku": "DR-WRG [cite: 141]"
  },
  {
    "product_name": "Grater Rose Gold [cite: 147]",
    "description": "This rose-gold grater brings elegance to everyday prep. With sharp blades and a sleek silhouette, it makes zesting and shredding feel effortless, combining function with refined appeal. [cite: 148]",
    "features": "Fine grating surface [cite: 150], Slimline frame [cite: 151], Smooth Operation [cite: 152], Everyday prep tool [cite: 153]",
    "dimensions": "26.5 x 5.6 x 2 cm, 78g [cite: 154]",
    "material": "STAINLESS STEEL [cite: 155]",
    "price": "366 [cite: 156]",
    "sku": "DR-GRRG [cite: 157]"
  },
  {
    "product_name": "Whisk (Big) Rose Gold [cite: 160]",
    "description": "Crafted for finesse and finished in rose gold, this egg beater adds quiet sophistication to your prep. [cite: 161] Built to blend, whip, and fold with ease, it brings refinement to everyday baking. [cite: 162]",
    "features": "Smooth turning handle [cite: 164], Loop-wire beater [cite: 165], Balanced in motion [cite: 166], Luxe kitchen staple [cite: 167]",
    "dimensions": "25.6 x 4.8 x 4.8 cm, 65g [cite: 168]",
    "material": "STAINLESS STEEL [cite: 169]",
    "price": "366 [cite: 170]",
    "sku": "DR-EGBRG [cite: 171]"
  },
  {
    "product_name": "Jhara (Strainer) Gold [cite: 174]",
    "description": "Designed for precision and control, this fine-mesh strainer features a sturdy wood-textured grip. [cite: 174] From skicming oil to lifting fritters, it blends performance with timeless appeal. [cite: 175]",
    "features": "Fine mesh bowl [cite: 178], Long wood-look handle in 3 sizes [cite: 179], Ideal for frying [cite: 180], Heat-safe design [cite: 181]",
    "dimensions": "Large: 43.5 x 18 x 4 cm 176g [cite: 183] | Medium: 42 x 15 x 3.5 cm 164g | Small: 40 x 13.8 x 3.2 cm 149g [cite: 185]",
    "material": "STAINLESS STEEL [cite: 185]",
    "price": "Large: 611 [cite: 184] | Medium: 583 | Small: 553 [cite: 186]",
    "sku": "DR-OS [cite: 187]"
  },
  {
    "product_name": "Soup/Juice Strainer, Gold [cite: 189]",
    "description": "Gracefully constructed with a fine mesh, these oversized strainers offer balance finesse. [cite: 189] From rinsing grains to sifting flour, they bring precision to everyday kitchen rituals. [cite: 190]",
    "features": "Wide mesh surface [cite: 192], Available in 2 sizes [cite: 193], Multi-use utility [cite: 194], Gold-toned rim [cite: 195]",
    "dimensions": "Large: 38.5 x 20 x 3.5 cm 100g | Medium: 34 x 16 x 3.5 cm 80g [cite: 197]",
    "material": "STAINLESS STEEL [cite: 199]",
    "price": "Large: 635 | Medium: 544 [cite: 198]",
    "sku": "DR-SSG [cite: 200]"
  },
  {
    "product_name": "Scooper with Trigger Gold [cite: 202]",
    "description": "Bold in shape and smooth in motion, this gold-toned scooper delivers perfect servings with a single press. [cite: 203] Defined by its sculptural shine, it brings precision to the coldest indulgences. [cite: 204]",
    "features": "Precision Trigger Control [cite: 206], Sculpted Grip Handle [cite: 207], Seamless Metal Body, Balanced Weight Design [cite: 208]",
    "dimensions": "18 x 4.8 x 3 cm, 71g [cite: 209, 210]",
    "material": "STAINLESS STEEL [cite: 211]",
    "price": "567 [cite: 211]",
    "sku": "DR-SWTG [cite: 212]"
  },
  {
    "product_name": "Scooper with Trigger Black [cite: 215]",
    "description": "Bold in shape and smooth in motion, this gold-toned scooper delivers perfect servings with a single press. [cite: 216] Defined by its sculptural shine, it brings precision to the coldest indulgences. [cite: 217]",
    "features": "Precision Trigger Control [cite: 219], Sculpted Grip Handle [cite: 220], Seamless Metal Body [cite: 221], Balanced Weight Design [cite: 222]",
    "dimensions": "18 x 4.8 x 3 cm, 71g [cite: 223, 224]",
    "material": "STAINLESS STEEL [cite: 225]",
    "price": "567 [cite: 225]",
    "sku": "DR-SWTG [cite: 226]"
  },
  {
    "product_name": "Scooper Gold [cite: 228]",
    "description": "Minimal in form, grounded in function this gold-finished scooper glides through frozen desserts with quiet ease. [cite: 229] Balanced in curve, it blends utility with understated luxury. [cite: 230]",
    "features": "Matte gold touch [cite: 233], Easy-grip design [cite: 234], Glide-through scooping [cite: 235], Durable finish [cite: 236]",
    "dimensions": "17.5 x 4.2 x 3.4 cm, 83g [cite: 237]",
    "material": "ALUMINIUM [cite: 238]",
    "price": "371 [cite: 239]",
    "sku": "DR-SG [cite: 240]"
  },
  {
    "product_name": "Scooper Black [cite: 243]",
    "description": "Defined by simplicity and strength, this matte black scooper delivers clean, effortless serves. [cite: 244] Its sculpted profile and satin finish lend modern character to a classic kitchen tool. [cite: 245]",
    "features": "Matte black touch [cite: 247], Easy-grip design [cite: 248], Glide-through scooping [cite: 249], Durable finish [cite: 250]",
    "dimensions": "17.5 x 4.2 x 3.4 cm, 83g [cite: 251]",
    "material": "ALUMINIUM [cite: 252]",
    "price": "371 [cite: 253]",
    "sku": "DR-SB [cite: 254]"
  },
  {
    "product_name": "Children's Cutlery Fruits [cite: 257]",
    "description": "Playful in spirit and polished in finish, this golden set pairs daily function with cheerful detail. [cite: 257] Topped with soft-touch icons, each piece brings joy and quiet luxury to small hands. [cite: 258]",
    "features": "Soft-touch toppers [cite: 261], Rounded edges [cite: 262], Lightweight set [cite: 263], Gift-ready [cite: 264]",
    "dimensions": "16 x 1 x 1 cm, 25g [cite: 265]",
    "material": "STAINLESS STEEL [cite: 266]",
    "price": "595 [cite: 267]",
    "sku": "DR-CSPG [cite: 268]"
  },
  {
    "product_name": "Children's Cutlery Animals [cite: 273]",
    "description": "Playful in spirit and polished in finish, this golden set pairs daily function with cheerful detail. [cite: 273] Topped with soft-touch icons, each piece brings joy and quiet luxury to small hands. [cite: 274]",
    "features": "Soft-touch toppers [cite: 277], Rounded edges [cite: 278], Lightweight set [cite: 279], Gift-ready [cite: 280]",
    "dimensions": "16 x 1 x 1 cm, 30g [cite: 281]",
    "material": "STAINLESS STEEL [cite: 282]",
    "price": "595 [cite: 283]",
    "sku": "DR-CSPG [cite: 284]"
  },
  {
    "product_name": "Snacks Server [cite: 286]",
    "description": "Sculpted in fine mesh and finished in gold and rose-gold tones, these baskets add elegance to everyday plating. [cite: 287] Ideal for fries, small bites, or café-style sides, they bring charm to any setting. [cite: 288]",
    "features": "Mesh basket body [cite: 290], Elegant plated Gold/Rose Gold finish [cite: 291], Compact and durable [cite: 292], Easy to rinse clean [cite: 293]",
    "dimensions": "16.5 x 8.8 x 8.8 cm, 140g [cite: 294]",
    "material": "STAINLESS STEEL [cite: 295]",
    "price": "663 [cite: 296]",
    "sku": "DR-FFS [cite: 297]"
  },
  {
    "product_name": "Shot Glasses with Tray [cite: 300]",
    "description": "Vibrant and sculptural, this six-piece shot glass set rests in a curved wooden tray for a striking display. [cite: 300] Each glass holds a unique burst of color beneath crystal clarity that makes every pour feel celebratory. [cite: 301]",
    "features": "Set of 6 glasses [cite: 303], Curved wooden tray [cite: 304], Colored glass bases [cite: 305], Display-worthy serveware [cite: 306]",
    "dimensions": "33.8 x 8.5 x 9 cm, 883g [cite: 307]",
    "material": "WOOD/GLASS [cite: 308]",
    "price": "1402 [cite: 309]",
    "sku": "DR-SGWT [cite: 310]"
  },
  {
    "product_name": "Reusable Chopsticks [cite: 313]",
    "description": "Sleek, balanced, and built to last, these reusable chopsticks bring quiet sophistication to the table. [cite: 313] Finished in gold and rose-gold tones, they pair daily utility with a refined dining aesthetic. [cite: 314]",
    "features": "Gold / Rose-Gold PVD Finish [cite: 316], Reusable and hygienic [cite: 317], Everyday dining essential [cite: 318], Rust-Resistant [cite: 319]",
    "dimensions": "23.9 x 0.7 x 0.7 cm, 30g [cite: 320]",
    "material": "STAINLESS STEEL [cite: 321]",
    "price": "205 [cite: 322]",
    "sku": "DR-CHPS [cite: 323]"
  },
  {
    "product_name": "Buffet Tongs [cite: 325]",
    "description": "With a hammered grip and polished finish, these sculpted tongs offer a refined way to serve with control and style. [cite: 326] In gold, rose gold, or silver, each piece elevates the buffet with effortless function. [cite: 327]",
    "features": "Gold/Rose-Gold / Silver PVD Finish [cite: 329], Polished serving ends [cite: 330], Balanced in hand [cite: 331], Textured grip [cite: 332]",
    "dimensions": "26.5 x 1.5 x 4.5 cm, 136g [cite: 333]",
    "material": "STAINLESS STEEL [cite: 334]",
    "price": "593 [cite: 335]",
    "sku": "DR-BFTNG [cite: 336]"
  },
  {
    "product_name": "Serving Tongs [cite: 339]",
    "description": "A curated set of golden tongs, each shaped for precision and elegance. [cite: 340] From starters to desserts, they blend striking form with everyday function made to elevate any table. [cite: 341]",
    "features": "Mixed functional shapes [cite: 343], Ergonomic Grip [cite: 344], Lightweight and sturdy [cite: 345], Multi-purpose use [cite: 346]",
    "dimensions": "23.5 x 1 x 5 cm, 82g [cite: 347]",
    "material": "STAINLESS STEEL [cite: 348]",
    "price": "334 [cite: 348]",
    "sku": "DR-GOTNG [cite: 349]"
  }
]
"""

# Strip out [cite: XX]
cleaned_json = re.sub(r'\[cite:\s*[\d,\s]*\]', '', raw_json).strip()

with open('/Users/saikiran/Documents/Daily-rituals/index.html', 'r') as f:
    html = f.read()

modal_html = '''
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
          
          <button class="btn btn-filled" style="width: 100%; margin-top: 2rem;">Inquire Now</button>
        </div>
      </div>
    </div>
  </div>
'''

if "<!-- PRODUCT MODAL -->" not in html:
    html = html.replace('<!-- 9. FOOTER -->', modal_html + '\\n  <!-- 9. FOOTER -->')

modal_css = '''
    /* PRODUCT MODAL */
    .product-modal-overlay {
      position: fixed;
      top: 0;
      left: 0;
      width: 100vw;
      height: 100vh;
      background: rgba(28, 26, 23, 0.8);
      backdrop-filter: blur(8px);
      z-index: 1000;
      display: flex;
      justify-content: flex-end;
      opacity: 0;
      pointer-events: none;
      transition: opacity 0.4s ease;
    }

    .product-modal-overlay.active {
      opacity: 1;
      pointer-events: auto;
    }

    .product-modal-content {
      width: 100%;
      max-width: 600px;
      height: 100vh;
      background: var(--bg);
      padding: 4rem 3rem;
      transform: translateX(100%);
      transition: transform 0.5s cubic-bezier(0.16, 1, 0.3, 1);
      overflow-y: auto;
      position: relative;
    }
    
    @media (max-width: 600px) {
      .product-modal-content {
        padding: 4rem 1.5rem;
      }
    }

    .product-modal-overlay.active .product-modal-content {
      transform: translateX(0);
    }

    .close-modal-btn {
      position: absolute;
      top: 1rem;
      right: 1.5rem;
      background: transparent;
      border: none;
      font-size: 2.5rem;
      cursor: pointer;
      color: var(--text);
      transition: color 0.3s;
    }
    .close-modal-btn:hover { color: var(--accent); }

    .modal-grid { display: flex; flex-direction: column; gap: 2rem; }

    .modal-image-container {
      width: 100%;
      aspect-ratio: 4/5;
      background: #EDE8DF;
      display: flex;
      align-items: center;
      justify-content: center;
      border-radius: 4px;
      overflow: hidden;
    }

    .modal-image-container img {
      width: 100%;
      height: 100%;
      object-fit: contain;
      mix-blend-mode: multiply;
    }

    .modal-sku { font-size: 0.8rem; letter-spacing: 0.1em; color: var(--secondary); text-transform: uppercase; margin-bottom: 0.5rem; }
    .modal-title { font-size: 2.5rem; line-height: 1.1; margin-bottom: 1rem; font-style: italic; }
    .modal-price { font-size: 1.25rem; color: var(--accent); margin-bottom: 2rem; font-weight: 500; }
    .modal-desc { line-height: 1.6; color: #4A4641; margin-bottom: 2rem; }

    .modal-specs {
      border-top: 1px solid rgba(0,0,0,0.1);
      border-bottom: 1px solid rgba(0,0,0,0.1);
      padding: 1.5rem 0;
      margin-bottom: 2rem;
      font-size: 0.9rem;
    }
    .spec-row { display: flex; justify-content: space-between; margin-bottom: 0.5rem; }
    .spec-row:last-child { margin-bottom: 0; }

    .modal-features-container strong { display: block; margin-bottom: 1rem; font-size: 1.1rem;}
    #modal-features { list-style: none; }
    #modal-features li {
      position: relative;
      padding-left: 1.5rem;
      margin-bottom: 0.8rem;
      font-size: 0.9rem;
      color: #4A4641;
    }
    #modal-features li::before {
      content: '';
      position: absolute;
      left: 0;
      top: 6px;
      width: 6px;
      height: 6px;
      background: var(--accent);
      border-radius: 50%;
    }
    
    .product-card {
        cursor: pointer;
    }
    .product-image img {
        width: 100%;
        height: 100%;
        object-fit: contain;
        mix-blend-mode: multiply;
        transition: transform 0.4s ease;
    }
    .product-card:hover .product-image img {
        transform: scale(1.05);
    }
'''

if "/* PRODUCT MODAL */" not in html:
    html = html.replace('</style>', modal_css + '\\n  </style>')

products_js = f"""    const productsDataStr = String.raw`{cleaned_json}`;
    const products = JSON.parse(productsDataStr);
    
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
      
      // Default to trying SKU.png, fallback to products-image/1.png
      imgElem.src = `./SKU_Matched_Images/${{skuClean}}.png`;
      imgElem.onerror = () => {{ imgElem.src = './products-image/1.png'; }};

      modalOverlay.classList.add('active');
      lenis.stop();
    }}

    btnCloseModal.addEventListener('click', () => {{
      modalOverlay.classList.remove('active');
      lenis.start();
    }});
    
    modalOverlay.addEventListener('click', (e) => {{
        if(e.target === modalOverlay) {{
            modalOverlay.classList.remove('active');
            lenis.start();
        }}
    }});

    const productsGrid = document.querySelector('.products-grid');
    productsGrid.innerHTML = '';
    products.forEach((prod, i) => {{
      const card = document.createElement('div');
      card.className = 'product-card gsap-reveal-product';
      
      const skuClean = prod.sku.trim();
      const imgPath = `./SKU_Matched_Images/${{skuClean}}.png`;
      
      card.innerHTML = `
        <div class="product-image">
            <img src="${{imgPath}}" alt="${{prod.product_name}}" onerror="this.src='./products-image/1.png'"/>
        </div>
        <h3 class="product-title">${{prod.product_name}}</h3>
        <p class="product-desc">${{prod.description}}</p>
        <p class="product-price">₹${{prod.price}}</p>
      `;
      
      card.addEventListener('click', () => openModal(prod));
      productsGrid.appendChild(card);
    }});
"""

# Replace the original products block
import re
html = re.sub(r'const products = \[\s*\{ name:.*?productsGrid\.appendChild\(card\);\n    \}\);', products_js, html, flags=re.DOTALL)

with open('/Users/saikiran/Documents/Daily-rituals/index.html', 'w') as f:
    f.write(html)
