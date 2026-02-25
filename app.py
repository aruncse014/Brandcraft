import os
import streamlit as st
from io import BytesIO
from gemini_client import call_gemini
from fpdf import FPDF

st.set_page_config(page_title="BrandCraft", layout="wide")

PAGE_CSS = """
<style>
html, body, [class="main"] {background: #000000; color: #ffffff;}
.stApp * {color: #ffffff}
.brand-title {font-weight:700; font-size:48px;}
.mid {font-size:18px}
.mini-box {border:1px solid #222; padding:12px; min-height:80px}
.merge-wrap {height:240px; display:flex; align-items:center; justify-content:center; overflow:hidden}
.merge-left, .merge-right {font-size:84px; font-weight:800; color:#fff; position:relative}
.merge-left{transform-origin: right center}
.merge-right{transform-origin: left center}
</style>
"""

st.markdown(PAGE_CSS, unsafe_allow_html=True)

def cinematic_intro():
    intro_html = """
    <div class='merge-wrap'>
      <div style='position:relative;width:100%;'>
        <div id='left' class='merge-left' style='position:absolute;left:5%;'>Brand</div>
        <div id='right' class='merge-right' style='position:absolute;right:5%;'>Craft</div>
      </div>
    </div>
    <script>
    const left = document.getElementById('left');
    const right = document.getElementById('right');
    let step=0;
    const steps=300;
    const interval=10;
    const anim = setInterval(()=>{
      step++;
      const t = step/steps;
      left.style.transform = `translateX(${t*40}%) scale(${1-0.25*t}) rotate(${t*2}deg)`;
      right.style.transform = `translateX(-${t*40}%) scale(${1-0.25*t}) rotate(-${t*2}deg)`;
      left.style.opacity = `${1 - 0.6*t}`;
      right.style.opacity = `${1 - 0.6*t}`;
      if(step>=steps){ clearInterval(anim);
        setTimeout(()=>{document.querySelector('#main-input').scrollIntoView({behavior:'smooth'});},400);
      }
    }, interval);
    </script>
    """
    st.components.v1.html(intro_html, height=260)

def sidebar_navigation(sections):
    st.sidebar.markdown("**Navigate**")
    for s in sections:
        if st.sidebar.button(s):
            st.session_state.current_section = s

def generate_previews(user_text):
    boxes = [
        ("Logo", f"Create a 1-line concept for a logo for: {user_text}"),
        ("Website", f"Describe a minimal website structure for: {user_text}"),
        ("Tagline", f"Give 3 short taglines for: {user_text}"),
        ("Ads", f"Give 2 ad ideas (headline+body) for: {user_text}"),
        ("Supply Chain", f"Short supply chain considerations for: {user_text}"),
    ]
    results = {}
    from gemini_client import call_gemini_image
    for key, prompt in boxes:
        try:
            if key == 'Logo':
                # get a short text summary and an image
                text_resp = call_gemini(prompt, max_output_tokens=80)
                img_bytes = call_gemini_image(prompt, size='512x256')
                results[key] = {'text': text_resp.strip(), 'image': img_bytes}
            else:
                resp = call_gemini(prompt, max_output_tokens=120)
                results[key] = {'text': resp.strip()}
        except Exception:
            results[key] = {'text': "(AI unavailable)"}
    return results

def generate_full_brand(user_text):
    """Generate comprehensive brand report with all sections."""
    prompt = f"""You are an expert branding AI. For the following business idea: {user_text}
    
Provide a COMPREHENSIVE BRAND REPORT with EXACTLY these sections (use clear headers):

## BUSINESS ANALYSIS
Analyze the business idea and market opportunity. Provide 2-3 paragraphs of insight.

## SHOP NAME SUGGESTIONS
List 5 creative, memorable shop names with 1 line explanation each.

## LOGO & VISUAL IDENTITY
Describe 3 distinct logo concepts with visual descriptions and brand personality for each.

## TAGLINES
Provide 5 catchy, memorable taglines that capture the brand essence.

## LOCATION STRATEGY
Suggest 3 ideal locations/markets (geographic or platform-based) with reasoning.

## SUPPLY CHAIN & OPERATIONS
Outline a realistic supply chain, sourcing strategy, and operational logistics.

## MARKETING & AD CAMPAIGNS
Suggest 3 distinct marketing campaigns:
1. Social Media Campaign (platform, content, target audience)
2. Traditional Marketing (type, messaging, channels)
3. Influencer/Partnership strategy

## PRICING & REVENUE MODEL
Estimate product/service pricing, revenue model, and value proposition with justification.

## COMPETITIVE ADVANTAGES
List 5 key competitive advantages and differentiation points.

Be specific, realistic, and inspiring. Use actual examples where relevant."""
    resp = call_gemini(prompt, max_output_tokens=1500)
    return resp

def create_pdf(content_text, title="BrandCraft Summary"):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    pdf.multi_cell(0, 6, content_text)
    # FPDF.output(dest='S') returns the PDF as a string; encode to bytes
    pdf_str = pdf.output(dest='S')
    if isinstance(pdf_str, str):
        pdf_bytes = pdf_str.encode('latin-1')
    else:
        pdf_bytes = bytes(pdf_str)
    bio = BytesIO(pdf_bytes)
    bio.seek(0)
    return bio

def main():
    st.markdown("<div style='display:flex;justify-content:space-between;align-items:center'><div class=\"brand-title\">Brand</div><div class=\"brand-title\">Craft</div></div>", unsafe_allow_html=True)
    cinematic_intro()

    st.markdown("<div id='main-input'></div>", unsafe_allow_html=True)

    with st.container():
        col1, col2 = st.columns([3,1])
        with col1:
            st.markdown("## Tell us your business idea and location", unsafe_allow_html=True)
            user_text = st.text_input("Business idea + Location", key='user_text')
            launch = st.button("Launch BrandCraft")
        with col2:
            st.markdown("**Preview Boxes**")
            st.write("Click a box for details in the sidebar.")

    previews = {k:"(waiting)" for k in ["Logo","Website","Tagline","Ads","Supply Chain"]}
    if user_text:
        with st.spinner('Generating previews...'):
            previews = generate_previews(user_text)

    cols = st.columns(5)
    keys = list(previews.keys())
    for i, c in enumerate(cols):
        k = keys[i]
        with c:
            if st.button(k, key=f"btn_{k}"):
                st.session_state.sidebar_detail = k
            content = previews[k]
            if isinstance(content, dict):
                text = content.get('text','')
                img = content.get('image')
                if img:
                    try:
                        st.image(img, use_container_width=True)
                    except Exception:
                        # fallback to showing text if image fails
                        pass
                st.markdown(f"<div class='mini-box'><b>{k}</b><div class='mid'>{text}</div></div>", unsafe_allow_html=True)
            else:
                st.markdown(f"<div class='mini-box'><b>{k}</b><div class='mid'>{content}</div></div>", unsafe_allow_html=True)

    st.sidebar.title("BrandCraft Details")
    st.sidebar.write("Click preview boxes to see more.")
    detail = st.sidebar.empty()
    if 'sidebar_detail' in st.session_state:
        sel = st.session_state.sidebar_detail
        detail.markdown(f"**{sel} Details**\n\n{previews.get(sel,'')}\n\n(Use Launch to generate the full plan.)")
    else:
        detail.markdown("**No box selected**")

    sections = ["Shop Name Suggestions","Taglines","Location","Ads ideas","Supply Chain overview","Logos","Website URL suggestions","Price Estimation"]
    sidebar_navigation(sections)

    if launch and user_text:
        st.session_state.generated = True
        with st.spinner('Generating full BrandCraft output...'):
            try:
                full = generate_full_brand(user_text)
                st.session_state.full_output = full
            except Exception as e:
                st.error(f"Generation failed: {e}")

    if st.session_state.get('generated'):
        st.markdown("# 🎯 BrandCraft AI Generated")
        output = st.session_state.get('full_output','(no output)')
        
        # Display the full structured output with better formatting
        output_html = output.replace('\n', '<br>').replace('## ', '<h3 style="color:#fff;margin-top:20px;">').replace('</h3>', '</h3>')
        st.markdown(f"<div class='mini-box mid'>{output_html}</div>", unsafe_allow_html=True)
        
        # Add spacing and download button
        st.divider()
        col1, col2 = st.columns([2, 1])
        with col1:
            st.markdown("### 📊 Export Your Brand Strategy")
        with col2:
            try:
                pdf_bytes = create_pdf(output)
                st.download_button(
                    label="📥 Download as PDF", 
                    data=pdf_bytes, 
                    file_name="brandcraft_summary.pdf", 
                    mime='application/pdf',
                    use_container_width=True
                )
            except Exception as e:
                st.warning(f"PDF export unavailable: {e}")

if __name__ == '__main__':
    main()
