import os
import requests
import random
import textwrap

# Try to load local secrets file (optional). This lets users keep keys out of environment variables.
secrets_local = None
try:
    import secrets_local as _sl  # optional local file, not checked into repo
    secrets_local = _sl
except Exception:
    secrets_local = None


def _mock_generate(prompt: str) -> str:
    """Return realistic mocked AI response based on the prompt."""
    seed = abs(hash(prompt)) % (2**32)
    rnd = random.Random(seed)
    
    lower_prompt = prompt.lower()
    
    if 'logo' in lower_prompt:
        concepts = [
            '**Concept 1: Modern Geometric** - Clean, minimalist geometric shapes forming an abstract icon. Bold sans-serif wordmark below. Colors: black, white, with one accent color.',
            '**Concept 2: Handcrafted** - Hand-drawn elements suggesting authenticity. Organic curves and custom typography. Warm, inviting color palette.',
            '**Concept 3: Tech-Forward** - Gradient-based design with modern iconography. Sleek, scalable vector artwork suitable for digital-first branding.'
        ]
        return rnd.choice(concepts)
    
    if 'tagline' in lower_prompt:
        taglines = [
            '1. "Crafted with Purpose"\n2. "Where Innovation Meets Quality"\n3. "Your Success, Our Mission"\n4. "Think Beyond, Build Better"\n5. "Authentic. Reliable. Exceptional."'
        ]
        return taglines[0]
    
    if 'website' in lower_prompt:
        return '''**Website Structure:**
- **Homepage**: Hero section with brand mission, featured products/services
- **Shop/Products**: Grid layout with filters, detailed product pages
- **About**: Brand story, values, team section
- **Blog**: Industry insights and case studies
- **Contact**: Multiple contact methods, inquiry forms
- **Footer**: Newsletter signup, social links, policies'''
    
    if 'supply chain' in lower_prompt:
        return '''**Supply Chain Strategy:**
- Sourcing: Partner with vetted local/sustainable suppliers
- Manufacturing: Small-batch production for quality control
- Inventory: Just-in-time inventory to reduce waste
- Distribution: Direct-to-consumer (DTC) sales via website + marketplace partners
- Quality Assurance: Multi-checkpoint testing before customer delivery
- Returns/Sustainability: Easy returns program, recyclable packaging'''
    
    if 'ad' in lower_prompt:
        return '''**Campaign 1: Social Media Blitz**
Headline: "Transform Your [Industry] Today"
Body: Featured customer testimonials, before/after visuals, limited-time offers. Platforms: Instagram, TikTok, Facebook.

**Campaign 2: Email Marketing**
Headline: "Exclusive Insider Offer: 20% Off First Purchase"
Body: Educational content about industry trends, product benefits, customer stories.

**Campaign 3: Influencer Partnership**
Partner with 3-5 micro-influencers in your niche for authentic product reviews and lifestyle content.'''
    
    if 'business' in lower_prompt:
        return '''**Market Analysis & Opportunity:**
This is a growing market segment with strong demand for high-quality, authentic solutions. Consumers increasingly seek brands that align with their values. Direct-to-consumer models have proven successful in reducing costs and improving customer relationships. Initial market entry should focus on digital channels for rapid scaling and customer validation.'''
    
    if 'shop name' in lower_prompt or 'name suggest' in lower_prompt:
        return '''1. **Essence Studios** - Suggests craftsmanship and creative excellence
2. **Artisan & Co.** - Implies quality, tradition, and collaboration
3. **Momentum Collective** - Modern, growth-oriented positioning
4. **Catalyst Innovation** - Emphasizes transformative solutions
5. **Haven Goods** - Warm, welcoming, premium positioning'''
    
    if 'location' in lower_prompt or 'market' in lower_prompt:
        return '''**Strategic Location Options:**

1. **Online (Shopify/Website)**: Lowest barrier to entry, global reach, 24/7 operations. Recommend starting here.

2. **Urban Population Centers**: High foot traffic, affluent demographics, strong brand awareness potential. Cost: High rent but proven ROI.

3. **Niche Platforms**: Amazon, Etsy, specialty marketplaces based on product category. Lower fees than own website initially.

**Recommendation**: Start online, expand to physical pop-up locations after validating product-market fit.'''
    
    # Generic fallback for comprehensive reports
    return '''## BUSINESS ANALYSIS
This business idea presents a significant market opportunity with differentiation potential. Key success factors include understanding customer pain points, building brand awareness, and maintaining operational excellence. The addressable market is growing, with increasing consumer preference for quality and authenticity.

## SHOP NAME SUGGESTIONS
1. Craft & Purpose Co.
2. Essence Studios
3. Momentum Collective
4. Authentic Goods
5. Elevate Premium

## LOGO & VISUAL IDENTITY
- Modern, clean aesthetic with memorable icon
- Color palette reflecting brand values
- Scalable across digital and print media

## TAGLINES
- Where Quality Meets Purpose
- Authentically Yours
- Built to Inspire
- Your Trusted Partner
- Excellence Simplified

## LOCATION STRATEGY
Primary: Online via e-commerce website
Secondary: Pop-up experiences in high-traffic urban locations
Marketplace presence: Amazon, specialized platforms

## SUPPLY CHAIN & OPERATIONS
Direct sourcing from quality suppliers, small-batch manufacturing with QA checkpoints, efficient fulfillment with eco-friendly packaging.

## MARKETING & AD CAMPAIGNS
Social media content marketing, influencer partnerships, email nurturing, and community building around brand values.

## PRICING & REVENUE MODEL
Premium positioning with value-justified pricing, multiple revenue streams (products, services, subscription options).

## COMPETITIVE ADVANTAGES
Unique brand story, superior quality, exceptional customer service, community engagement, sustainability focus.'''


def _mock_image(prompt: str, size: str = '512x512') -> bytes:
    """Return a branded SVG image as bytes (mock) with better visuals."""
    seed = abs(hash(prompt)) % (2**32)
    rnd = random.Random(seed)
    w, h = size.split('x')
    w, h = int(w), int(h)
    
    # Generate deterministic color scheme
    colors = [
        ('#2E86AB', '#A23B72', '#F18F01'),  # Blue, Purple, Orange
        ('#06436B', '#118B9B', '#ECA72C'),  # Dark Blue, Teal, Yellow
        ('#2A9D8F', '#E9C46A', '#F4A261'),  # Teal, Gold, Coral
        ('#264653', '#2A9D8F', '#E76F51'),  # Deep Blue, Green, Red
        ('#473B7B', '#B41B9C', '#F36F09'),  # Purple, Magenta, Orange
    ]
    color_set = colors[seed % len(colors)]
    primary = color_set[0]
    secondary = color_set[1]
    accent = color_set[2]
    
    # Generate SVG with shapes
    logo_types = [
        f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}">
    <defs>
        <linearGradient id="grad1" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" style="stop-color:{primary};stop-opacity:1" />
            <stop offset="100%" style="stop-color:{secondary};stop-opacity:1" />
        </linearGradient>
    </defs>
    <rect width="100%" height="100%" fill="#000000" />
    <circle cx="{w//2}" cy="{h//2}" r="{min(w,h)//3}" fill="url(#grad1)" />
    <circle cx="{w//2}" cy="{h//2}" r="{min(w,h)//4}" fill="#000000" />
    <text x="50%" y="85%" font-size="24" font-weight="bold" fill="{accent}" dominant-baseline="middle" text-anchor="middle">BRAND</text>
</svg>''',
        f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}">
    <rect width="100%" height="100%" fill="#000000" />
    <rect x="{w//6}" y="{h//6}" width="{w//3}" height="{w//3}" fill="{primary}" />
    <rect x="{w//2}" y="{h//6}" width="{w//3}" height="{w//3}" fill="{secondary}" opacity="0.7" />
    <rect x="{w//4}" y="{h//2}" width="{w//2}" height="{h//4}" fill="{accent}" />
    <text x="50%" y="90%" font-size="18" fill="white" dominant-baseline="middle" text-anchor="middle">CRAFT</text>
</svg>''',
        f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}">
    <rect width="100%" height="100%" fill="#000000" />
    <polygon points="{w//2},{h//5} {w//5},{h//4*3} {w//4*3},{h//4*3}" fill="{primary}" />
    <circle cx="{w//2}" cy="{h//2}" r="{min(w,h)//6}" fill="{secondary}" />
    <path d="M {w//3} {h//2} Q {w//2} {h//4} {w//3*2} {h//2}" stroke="{accent}" stroke-width="3" fill="none" />
    <text x="50%" y="85%" font-size="20" fill="white" dominant-baseline="middle" text-anchor="middle">DESIGN</text>
</svg>''',
    ]
    
    svg = rnd.choice(logo_types)
    return svg.encode('utf-8')


def call_gemini_image(prompt: str, size: str = '512x512') -> bytes:
    """
    Request image generation from Gemini-like endpoint. If no image endpoint or API key is set, returns a mock SVG image as bytes.

    Environment variables used:
    - GEMINI_API_KEY
    - GEMINI_IMAGE_ENDPOINT (optional; falls back to GEMINI_ENDPOINT)
    """
    api_key = os.getenv('GEMINI_API_KEY') or (getattr(secrets_local, 'GEMINI_API_KEY', None) if secrets_local else None)
    endpoint = (os.getenv('GEMINI_IMAGE_ENDPOINT') or os.getenv('GEMINI_ENDPOINT')) or (getattr(secrets_local, 'GEMINI_IMAGE_ENDPOINT', None) or getattr(secrets_local, 'GEMINI_ENDPOINT', None) if secrets_local else None)
    force_mock = os.getenv('GEMINI_MOCK', '').lower() in ('1', 'true', 'yes')

    if not api_key or not endpoint or force_mock:
        return _mock_image(prompt, size=size)

    headers = {
        'Authorization': f'Bearer {api_key}',
        'Content-Type': 'application/json'
    }
    payload = {
        'prompt': prompt,
        'size': size,
    }
    try:
        resp = requests.post(endpoint, headers=headers, json=payload, timeout=60)
        resp.raise_for_status()
        data = resp.json()
        # Handle common shapes:
        # OpenAI-like: {'data': [{'b64_json': '...'}]}
        if isinstance(data, dict):
            if 'data' in data and isinstance(data['data'], list) and data['data']:
                first = data['data'][0]
                if isinstance(first, dict) and 'b64_json' in first:
                    import base64
                    return base64.b64decode(first['b64_json'])
            # direct base64
            for key in ('b64_json','image_base64','base64'):
                if key in data:
                    import base64
                    return base64.b64decode(data[key])
            # URL returned
            if 'url' in data:
                # download the image
                img_resp = requests.get(data['url'])
                img_resp.raise_for_status()
                return img_resp.content
        # Fallback: return mock image
        return _mock_image(prompt, size=size)
    except Exception:
        return _mock_image(prompt, size=size)


def call_gemini(prompt: str, max_output_tokens: int = 256, model: str = None) -> str:
    """
    Gemini API caller with a safe offline/mock fallback.

    Behavior:
    - If environment variables `GEMINI_API_KEY` and `GEMINI_ENDPOINT` are set, call the endpoint.
    - Otherwise, return a deterministic mocked response so the app remains usable locally.
    """
    api_key = os.getenv('GEMINI_API_KEY') or (getattr(secrets_local, 'GEMINI_API_KEY', None) if secrets_local else None)
    endpoint = os.getenv('GEMINI_ENDPOINT') or (getattr(secrets_local, 'GEMINI_ENDPOINT', None) if secrets_local else None)
    force_mock = os.getenv('GEMINI_MOCK', '').lower() in ('1', 'true', 'yes')

    if not api_key or not endpoint or force_mock:
        return _mock_generate(prompt)

    headers = {
        'Authorization': f'Bearer {api_key}',
        'Content-Type': 'application/json'
    }
    payload = {
        'prompt': prompt,
        'max_output_tokens': max_output_tokens,
    }
    try:
        resp = requests.post(endpoint, headers=headers, json=payload, timeout=30)
        resp.raise_for_status()
        data = resp.json()
        # Try common response shapes
        if isinstance(data, dict):
            if 'candidates' in data and data['candidates']:
                # Gemini-like candidates structure
                cand = data['candidates'][0]
                if isinstance(cand, dict):
                    return cand.get('content') or cand.get('text') or str(cand)
                return str(cand)
            if 'output' in data and isinstance(data['output'], str):
                return data['output']
            for key in ('text', 'generated_text', 'content'):
                if key in data:
                    return data[key]
        return str(data)
    except Exception:
        # Fall back to mock content on real API failure (do not expose internal errors to UI)
        return _mock_generate(prompt)
