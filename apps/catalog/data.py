"""Simple storefront catalog data for Week 2 public pages."""

CATEGORIES = [
    {
        'slug': 'costumes',
        'name': 'Costumes',
        'url_name': 'costumes',
        'tagline': 'Party, theatre and festive looks',
        'description': 'Statement costumes crafted for stage performances, themed celebrations, and seasonal festivities.',
        'highlights': [
            'Velvet capes, evening gowns, and masquerade ensembles',
            'Comfortable linings made for long evenings',
            'Matching masks and trims available in Accessories',
        ],
        'image': 'images/midnight-velvet-masquerade-cape.jpg',
    },
    {
        'slug': 'wigs',
        'name': 'Wigs',
        'url_name': 'wigs',
        'tagline': 'Natural shades and bold colours',
        'description': 'Breathable, style-ready wigs in classic natural shades and bold colours for effortless fit.',
        'highlights': [
            'Adjustable inner caps for a comfortable fit',
            'Heat-friendly fibres across bob, wave, and curl styles',
            'Simple care guidance included with every piece',
        ],
        'image': 'images/chestnut-soft-wave-wig.jpg',
    },
    {
        'slug': 'lingerie',
        'name': 'Lingerie',
        'url_name': 'lingerie',
        'tagline': 'Comfortable everyday and occasion sets',
        'description': 'Soft satin robes, breathable everyday essentials, and delicate lace occasion pieces.',
        'highlights': [
            'Smooth satin, cotton-modal, and soft lace fabrics',
            'Discreet packaging on every order',
            'Clear sizing guidance on every product page',
        ],
        'image': 'images/lavender-lace-bralette-pack.jpg',
    },
    {
        'slug': 'accessories',
        'name': 'Accessories',
        'url_name': 'accessories',
        'tagline': 'The finishing details',
        'description': 'Structured clutches, silk scarves, pearl jewellery, and hair pieces for day to evening.',
        'highlights': [
            'Coordinated plum, cream, and brushed-gold accents',
            'Lightweight statement earrings and hair combs',
            'Gift-ready pouches for special occasions',
        ],
        'image': 'images/deep-plum-leather-clutch.jpg',
    },
    {
        'slug': 'shoes',
        'name': 'Shoes',
        'url_name': 'shoes',
        'tagline': 'Heels, boots and flats',
        'description': 'Balanced heels, suede ankle boots, and cushioned flats made to pair with every outfit.',
        'highlights': [
            'Cushioned insoles across flats, heels, and boots',
            'Classic plum, champagne, ivory, and black colours',
            'Easy exchange support for size changes',
        ],
        'image': 'images/plum-suede-ankle-boot.jpg',
    },
]

PRODUCTS = [
    # Costumes
    {
        'slug': 'midnight-velvet-masquerade-cape',
        'name': 'Midnight Velvet Masquerade Cape',
        'category': 'costumes',
        'category_name': 'Costumes',
        'category_url_name': 'costumes',
        'price': 3499,
        'short_description': 'Floor-length plum velvet cape with a satin tie collar.',
        'description': 'Plush deep-plum velvet cape with satin lining, brushed-gold clasp, and hood for masquerade nights and stage events.',
        'sizes': ['S', 'M', 'L', 'XL'],
        'colors': ['Deep Plum', 'Midnight Black', 'Burgundy'],
        'care': 'Dry clean only. Steam lightly from the reverse side.',
        'availability': 'In stock',
        'image': 'images/midnight-velvet-masquerade-cape.jpg',
        'featured': False,
    },
    {
        'slug': 'royal-court-evening-gown',
        'name': 'Royal Court Evening Gown',
        'category': 'costumes',
        'category_name': 'Costumes',
        'category_url_name': 'costumes',
        'price': 5299,
        'short_description': 'Fitted bodice costume gown with pleated satin skirt.',
        'description': 'Classic stage silhouette with a structured bodice, sweeping pleated skirt, subtle gold trim, and hidden back zip.',
        'sizes': ['XS', 'S', 'M', 'L'],
        'colors': ['Orchid Plum', 'Champagne Gold'],
        'care': 'Dry clean recommended. Store on a padded hanger.',
        'availability': 'In stock',
        'image': 'images/royal-court-evening-gown.jpg',
        'featured': True,
    },
    {
        'slug': 'gilded-theatre-waistcoat-set',
        'name': 'Gilded Theatre Waistcoat Set',
        'category': 'costumes',
        'category_name': 'Costumes',
        'category_url_name': 'costumes',
        'price': 2899,
        'short_description': 'Tailored jacquard waistcoat paired with a matching cravat.',
        'description': 'Two-piece ensemble for themed parties and stage performances with woven jacquard fabric and antique-gold buttons.',
        'sizes': ['S', 'M', 'L', 'XL'],
        'colors': ['Plum Brocade', 'Slate Charcoal'],
        'care': 'Spot clean or gentle dry clean.',
        'availability': 'Limited stock',
        'image': 'images/gilded-theatre-waistcoat-set.jpg',
        'featured': False,
    },
    # Wigs
    {
        'slug': 'chestnut-soft-wave-wig',
        'name': 'Chestnut Soft Wave Wig',
        'category': 'wigs',
        'category_name': 'Wigs',
        'category_url_name': 'wigs',
        'price': 2499,
        'short_description': 'Mid-length layered waves in warm chestnut brown.',
        'description': 'Salon-styled waves with a natural centre part, lightweight lace front, and adjustable breathable cap.',
        'sizes': ['Standard Cap'],
        'colors': ['Warm Chestnut', 'Dark Chocolate'],
        'care': 'Detangle gently with a wide-tooth comb. Wash in cool water.',
        'availability': 'In stock',
        'image': 'images/chestnut-soft-wave-wig.jpg',
        'featured': False,
    },
    {
        'slug': 'espresso-sleek-bob-wig',
        'name': 'Espresso Sleek Bob Wig',
        'category': 'wigs',
        'category_name': 'Wigs',
        'category_url_name': 'wigs',
        'price': 2199,
        'short_description': 'Chin-length precision bob with soft natural shine.',
        'description': 'Modern bob crafted from heat-friendly fibres that hold their smooth curve for everyday and costume styling.',
        'sizes': ['Standard Cap'],
        'colors': ['Espresso', 'Jet Black', 'Muted Plum'],
        'care': 'Store on a wig stand to keep its shape. Keep below 150°C.',
        'availability': 'In stock',
        'image': 'images/espresso-sleek-bob-wig.jpg',
        'featured': True,
    },
    {
        'slug': 'honey-blonde-curl-wig',
        'name': 'Honey Blonde Curl Wig',
        'category': 'wigs',
        'category_name': 'Wigs',
        'category_url_name': 'wigs',
        'price': 2799,
        'short_description': 'Voluminous bouncy curls in dimensional honey blonde.',
        'description': 'Softly blended roots with springy honey-blonde curls, inner combs, and elastic straps for a secure fit.',
        'sizes': ['Standard Cap'],
        'colors': ['Honey Blonde', 'Caramel Highlight'],
        'care': 'Finger-comb curls and air dry on a stand.',
        'availability': 'In stock',
        'image': 'images/honey-blonde-curl-wig.jpg',
        'featured': False,
    },
    # Lingerie
    {
        'slug': 'plum-satin-wrap-robe',
        'name': 'Plum Satin Wrap Robe',
        'category': 'lingerie',
        'category_name': 'Lingerie',
        'category_url_name': 'lingerie',
        'price': 1899,
        'short_description': 'Silky mid-length wrap robe with matching waist tie.',
        'description': 'Fluid satin loungewear with relaxed sleeves and smooth French seams, packed discreetly in a cotton pouch.',
        'sizes': ['S', 'M', 'L', 'XL'],
        'colors': ['Muted Plum', 'Ivory Pearl'],
        'care': 'Hand wash cold or gentle cycle. Air dry flat.',
        'availability': 'In stock',
        'image': 'images/lavender-lace-bralette-pack.jpg',
        'featured': False,
    },
    {
        'slug': 'ivory-silk-camisole-set',
        'name': 'Ivory Silk Camisole Set',
        'category': 'lingerie',
        'category_name': 'Lingerie',
        'category_url_name': 'lingerie',
        'price': 2299,
        'short_description': 'Two-piece camisole and lounge shorts with lace trim.',
        'description': 'Lightweight sleepwear finished with lavender lace along the neckline and adjustable shoulder straps.',
        'sizes': ['XS', 'S', 'M', 'L'],
        'colors': ['Ivory', 'Dusty Lavender'],
        'care': 'Cold delicate wash with mild detergent. Do not wring.',
        'availability': 'In stock',
        'image': 'images/lavender-lace-bralette-pack.jpg',
        'featured': False,
    },
    {
        'slug': 'lavender-lace-bralette-pack',
        'name': 'Lavender Lace Bralette Duo',
        'category': 'lingerie',
        'category_name': 'Lingerie',
        'category_url_name': 'lingerie',
        'price': 1499,
        'short_description': 'Wire-free soft lace essentials designed for daily wear.',
        'description': 'Breathable wire-free bralettes in muted lavender and porcelain cream with soft cotton-modal lining.',
        'sizes': ['S', 'M', 'L', 'XL'],
        'colors': ['Lavender & Cream', 'Plum & Black'],
        'care': 'Hand wash cool and lay flat to dry.',
        'availability': 'Limited stock',
        'image': 'images/lavender-lace-bralette-pack.jpg',
        'featured': False,
    },
    # Accessories
    {
        'slug': 'deep-plum-leather-clutch',
        'name': 'Deep Plum Leather Clutch',
        'category': 'accessories',
        'category_name': 'Accessories',
        'category_url_name': 'accessories',
        'price': 1799,
        'short_description': 'Structured evening clutch with detachable gold chain.',
        'description': 'Compact faux-leather evening clutch with magnetic closure and detachable brushed-gold shoulder chain.',
        'sizes': ['One Size'],
        'colors': ['Deep Plum', 'Porcelain Cream', 'Black'],
        'care': 'Wipe with a soft dry cloth. Keep in dust pouch when stored.',
        'availability': 'In stock',
        'image': 'images/deep-plum-leather-clutch.jpg',
        'featured': False,
    },
    {
        'slug': 'plum-gold-silk-scarf',
        'name': 'Plum & Gold Silk Scarf',
        'category': 'accessories',
        'category_name': 'Accessories',
        'category_url_name': 'accessories',
        'price': 999,
        'short_description': 'Lightweight printed square scarf with hand-rolled edges.',
        'description': 'Botanical-motif scarf that styles neatly at the neck, on a bag handle, or woven through a hairstyle.',
        'sizes': ['70 × 70 cm'],
        'colors': ['Plum Gold', 'Mist Silver'],
        'care': 'Hand wash cool separately or dry clean.',
        'availability': 'In stock',
        'image': 'images/plum-gold-silk-scarf.jpg',
        'featured': True,
    },
    {
        'slug': 'pearl-drop-and-comb-set',
        'name': 'Pearl Drop & Hair Comb Set',
        'category': 'accessories',
        'category_name': 'Accessories',
        'category_url_name': 'accessories',
        'price': 1199,
        'short_description': 'Brushed-gold hair comb paired with pearl-style drops.',
        'description': 'Two-piece occasion accent combining warm gold-toned wirework with luminous pearl drops.',
        'sizes': ['One Size'],
        'colors': ['Brushed Gold / Pearl'],
        'care': 'Avoid direct perfume spray. Store inside the included box.',
        'availability': 'In stock',
        'image': 'images/plum-gold-silk-scarf.jpg',
        'featured': False,
    },
    # Shoes
    {
        'slug': 'plum-suede-ankle-boot',
        'name': 'Plum Suede Ankle Boot',
        'category': 'shoes',
        'category_name': 'Shoes',
        'category_url_name': 'shoes',
        'price': 3899,
        'short_description': 'Almond-toe suede bootie with a steady 5 cm block heel.',
        'description': 'Soft faux-suede ankle boot with side zip, padded footbed, and grippy sole for comfortable evening wear.',
        'sizes': ['UK 4', 'UK 5', 'UK 6', 'UK 7', 'UK 8'],
        'colors': ['Deep Plum', 'Classic Black'],
        'care': 'Brush gently with a soft suede brush. Avoid heavy rain.',
        'availability': 'In stock',
        'image': 'images/plum-suede-ankle-boot.jpg',
        'featured': False,
    },
    {
        'slug': 'champagne-satin-heeled-sandal',
        'name': 'Champagne Satin Heeled Sandal',
        'category': 'shoes',
        'category_name': 'Shoes',
        'category_url_name': 'shoes',
        'price': 3299,
        'short_description': 'Ankle-strap satin heel with cushioned arch lining.',
        'description': 'Subtle champagne sheen with an adjustable ankle strap and steady mid-height heel for festive looks.',
        'sizes': ['UK 3', 'UK 4', 'UK 5', 'UK 6', 'UK 7'],
        'colors': ['Champagne', 'Orchid Mist'],
        'care': 'Wipe gently with a damp soft cloth and air dry.',
        'availability': 'Limited stock',
        'image': 'images/cream-leather-ballet-flat.jpg',
        'featured': False,
    },
    {
        'slug': 'cream-leather-ballet-flat',
        'name': 'Cream Leather Ballet Flat',
        'category': 'shoes',
        'category_name': 'Shoes',
        'category_url_name': 'shoes',
        'price': 2199,
        'short_description': 'Minimalist rounded-toe flat with memory-foam insole.',
        'description': 'Flexible everyday flats finished in porcelain cream with a slim bow and cushioned interior.',
        'sizes': ['UK 3', 'UK 4', 'UK 5', 'UK 6', 'UK 7', 'UK 8'],
        'colors': ['Porcelain Cream', 'Plum Velvet'],
        'care': 'Clean with a soft cloth and keep stuffed with tissue.',
        'availability': 'In stock',
        'image': 'images/cream-leather-ballet-flat.jpg',
        'featured': True,
    },
]


def get_category(slug):
    for category in CATEGORIES:
        if category['slug'] == slug:
            return category
    return None


def get_product(slug):
    for product in PRODUCTS:
        if product['slug'] == slug:
            return product
    return None


def get_products_by_category(slug):
    return [product for product in PRODUCTS if product['category'] == slug]


def get_related_products(product):
    return [
        item for item in PRODUCTS
        if item['category'] == product['category'] and item['slug'] != product['slug']
    ][:3]


def search_products(query):
    text = (query or '').strip().lower()
    if not text:
        return []

    results = []
    for product in PRODUCTS:
        searchable = f"{product['name']} {product['category_name']} {product['short_description']} {' '.join(product['colors'])}".lower()
        if text in searchable:
            results.append(product)
    return results
