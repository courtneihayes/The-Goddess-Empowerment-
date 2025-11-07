import streamlit as st
import json
from datetime import datetime
import base64

# Page config
st.set_page_config(
    page_title="Divine Goddess Collective",
    page_icon="👑",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    .product-card {
        background: white;
        padding: 2rem;
        border-radius: 15px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        margin: 1rem 0;
        transition: transform 0.3s ease;
    }
    .product-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 6px 12px rgba(0,0,0,0.15);
    }
    .price-tag {
        font-size: 2rem;
        color: #764ba2;
        font-weight: bold;
    }
    .hero-text {
        color: white;
        text-align: center;
        padding: 2rem;
    }
    .testimonial {
        background: rgba(255,255,255,0.95);
        padding: 1.5rem;
        border-radius: 10px;
        margin: 1rem 0;
        border-left: 4px solid #764ba2;
    }
    </style>
""", unsafe_allow_html=True)

# Product database
PRODUCTS = {
    "affirmation_journal": {
        "name": "Queen's Daily Affirmation Journal",
        "price": 27.00,
        "description": "50-page guided journal with powerful affirmations for Black women to reclaim their power and manifest abundance.",
        "features": [
            "Daily affirmation prompts",
            "Gratitude tracking pages",
            "Goal-setting worksheets",
            "Beautiful melanin-centered artwork",
            "Printable PDF format"
        ],
        "emoji": "📔"
    },
    "self_care_planner": {
        "name": "Sacred Self-Care Planner",
        "price": 35.00,
        "description": "A comprehensive 90-day planner designed to help you prioritize yourself and build sustainable self-care routines.",
        "features": [
            "Weekly self-care planning pages",
            "Mood and energy trackers",
            "Boundary-setting exercises",
            "Self-love rituals",
            "Monthly reflection prompts"
        ],
        "emoji": "✨"
    },
    "wealth_workbook": {
        "name": "Wealth & Abundance Workbook",
        "price": 47.00,
        "description": "Break through money blocks and step into your financial goddess energy with this transformative workbook.",
        "features": [
            "Money mindset exercises",
            "Financial goal mapping",
            "Abundance affirmations",
            "Income tracking templates",
            "Investment planning guides"
        ],
        "emoji": "💰"
    },
    "digital_bundle": {
        "name": "Complete Goddess Bundle",
        "price": 97.00,
        "description": "All three products plus exclusive bonuses! Save $12 and get everything you need for your transformation journey.",
        "features": [
            "All 3 digital products",
            "BONUS: Vision board templates",
            "BONUS: Meditation audio guide",
            "Lifetime access and updates",
            "Private community access"
        ],
        "emoji": "👑"
    }
}

def main():
    # Header
    st.markdown("""
        <div class="hero-text">
            <h1>👑 Divine Goddess Collective 👑</h1>
            <h2>Empowering Black Women Through Digital Journals & Resources</h2>
            <p style="font-size: 1.2rem;">Step into your power. Create abundance. Live divinely.</p>
        </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.image("https://via.placeholder.com/300x200/764ba2/ffffff?text=Divine+Goddess", use_container_width=True)
        st.markdown("### 🌟 Why Choose Us?")
        st.markdown("""
        - ✨ Created by Black women, for Black women
        - 💜 Culturally affirming content
        - 📱 Instant digital download
        - 🔄 Lifetime access
        - 💰 Build your passive income empire
        """)
        
        st.markdown("---")
        st.markdown("### 💌 Join Our Community")
        email = st.text_input("Email Address")
        if st.button("Subscribe for Updates"):
            if email:
                st.success("Welcome to the Goddess Collective! 🎉")
    
    # Navigation
    menu = st.radio("", ["Shop Products", "Success Stories", "Start Your Own Business", "About"], horizontal=True)
    
    if menu == "Shop Products":
        show_products()
    elif menu == "Success Stories":
        show_testimonials()
    elif menu == "Start Your Own Business":
        show_business_guide()
    else:
        show_about()

def show_products():
    st.markdown("## 🛍️ Our Digital Products")
    st.markdown("*Instant download • Lifetime access • Money-back guarantee*")
    
    cols = st.columns(2)
    
    for idx, (key, product) in enumerate(PRODUCTS.items()):
        with cols[idx % 2]:
            st.markdown(f"""
                <div class="product-card">
                    <h2>{product['emoji']} {product['name']}</h2>
                    <p class="price-tag">${product['price']}</p>
                    <p>{product['description']}</p>
                </div>
            """, unsafe_allow_html=True)
            
            with st.expander("✨ What's Included"):
                for feature in product['features']:
                    st.markdown(f"✓ {feature}")
            
            if st.button(f"Add to Cart - ${product['price']}", key=key):
                st.session_state.setdefault('cart', []).append(product)
                st.success(f"Added {product['name']} to cart! 🎉")
    
    # Cart display
    if 'cart' in st.session_state and st.session_state.cart:
        st.markdown("---")
        st.markdown("## 🛒 Your Cart")
        total = sum(item['price'] for item in st.session_state.cart)
        
        for item in st.session_state.cart:
            st.markdown(f"**{item['name']}** - ${item['price']}")
        
        st.markdown(f"### Total: ${total:.2f}")
        
        if st.button("🎉 Checkout Now"):
            st.balloons()
            st.success("""
                Thank you for your purchase! 💜
                
                In a real implementation, this would connect to:
                - Stripe for payment processing
                - SendOwl or Gumroad for digital delivery
                - Email automation for customer onboarding
            """)
        
        if st.button("Clear Cart"):
            st.session_state.cart = []
            st.rerun()

def show_testimonials():
    st.markdown("## 💜 Success Stories from Our Goddesses")
    
    testimonials = [
        {
            "name": "Jasmine T.",
            "text": "The Affirmation Journal changed my life! I went from doubting myself daily to waking up knowing I'm capable of anything. I even started my own consulting business!",
            "product": "Queen's Daily Affirmation Journal"
        },
        {
            "name": "Nicole B.",
            "text": "I bought the Wealth Workbook and within 3 months, I increased my income by 40%! The money mindset shifts are REAL.",
            "product": "Wealth & Abundance Workbook"
        },
        {
            "name": "Alicia M.",
            "text": "As a busy mom, the Self-Care Planner helped me prioritize MYSELF without guilt. My family noticed the difference in my energy!",
            "product": "Sacred Self-Care Planner"
        },
        {
            "name": "Tanya R.",
            "text": "I purchased the Complete Bundle and started creating my own digital products. I made my first $1,000 in passive income last month! 🎉",
            "product": "Complete Goddess Bundle"
        }
    ]
    
    for testimonial in testimonials:
        st.markdown(f"""
            <div class="testimonial">
                <h3>⭐⭐⭐⭐⭐</h3>
                <p style="font-style: italic;">"{testimonial['text']}"</p>
                <p><strong>- {testimonial['name']}</strong></p>
                <p style="color: #764ba2; font-size: 0.9rem;">Purchased: {testimonial['product']}</p>
            </div>
        """, unsafe_allow_html=True)

def show_business_guide():
    st.markdown("## 💰 Build Your Passive Income Empire")
    
    st.markdown("""
        ### Why Digital Products?
        
        Digital products are the key to financial freedom because:
        - ✅ Create once, sell forever
        - ✅ No inventory or shipping
        - ✅ Automated income 24/7
        - ✅ High profit margins (90%+)
        - ✅ Scalable to 6-7 figures
    """)
    
    st.markdown("### 🎯 Your Roadmap to $10K/Month")
    
    steps = [
        ("1. Find Your Niche", "What knowledge or experience do you have that can help other Black women?"),
        ("2. Create Your Product", "Use Canva, Google Docs, or PowerPoint to create journals, planners, or guides"),
        ("3. Set Up Your Store", "Use platforms like Gumroad, SendOwl, or Shopify"),
        ("4. Market Your Products", "Instagram, Pinterest, TikTok - show up authentically"),
        ("5. Automate & Scale", "Email sequences, upsells, and bundles")
    ]
    
    for step, description in steps:
        with st.expander(step):
            st.markdown(f"**{description}**")
            st.markdown("---")
    
    st.markdown("""
        ### 💡 Product Ideas to Get Started:
        
        - Daily planners for busy moms
        - Budget trackers and financial worksheets
        - Fitness and meal planning journals
        - Business planning workbooks
        - Gratitude and manifestation journals
        - Social media content calendars
        - Recipe ebooks
        - Self-care checklists
        
        ### 🚀 Ready to Start?
        
        Download our **FREE** "Digital Product Starter Guide" and get templates to create your first product this week!
    """)
    
    if st.button("📥 Download FREE Starter Guide"):
        st.success("Check your email! Your guide is on the way. 💜")

def show_about():
    st.markdown("## 👑 About Divine Goddess Collective")
    
    st.markdown("""
        ### Our Mission
        
        We exist to empower Black women to:
        - Reconnect with their divine feminine energy
        - Build generational wealth through digital entrepreneurship
        - Create space for self-care and personal growth
        - Live abundantly and unapologetically
        
        ### Our Story
        
        Divine Goddess Collective was born from the desire to see more Black women winning financially
        while prioritizing their mental health and spiritual growth. Every product is crafted with
        intention, cultural awareness, and love.
        
        ### Our Values
        
        💜 **Empowerment** - We create tools that help you step into your power
        
        ✨ **Authenticity** - We celebrate Black women exactly as they are
        
        💰 **Financial Freedom** - We believe wealth is your birthright
        
        🌱 **Growth** - We support your continuous evolution
        
        ### Connect With Us
        
        📸 Instagram: @divinegoddess_collective
        
        📌 Pinterest: @divinegoddess
        
        💌 Email: hello@divinegoddess.com
        
        ---
        
        *Made with 💜 by Black women, for Black women*
    """)

if __name__ == "__main__":
    main()
