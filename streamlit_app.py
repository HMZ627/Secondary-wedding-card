import base64
import os
import streamlit as st
import streamlit.components.v1 as components

# Configure the page setting
st.set_page_config(
    page_title="Baraat Invitation - D/o Mr.Ahmer Mukhtar (Late)",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Hide Streamlit's native header, footer, toolbar, and internal badges
st.markdown(
    """
    <style>
        .block-container { padding: 0rem !important; }
        #MainMenu, header, footer,
        [data-testid="stToolbar"],
        [data-testid="stDecoration"],
        [data-testid="stStatusWidget"],
        [data-testid="stHeader"],
        .stAppDeployButton,
        .stDeployButton,
        .viewerBadge_container__1QSob,
        .viewerBadge_link__1S137,
        div[class*="viewerBadge"],
        div[class*="profileContainer"],
        div[class*="StatusWidget"],
        a[href*="streamlit.io"] {
            display: none !important;
            visibility: hidden !important;
        }
        iframe {
            height: 100vh !important;
            width: 100vw !important;
            border: none !important;
        }
    </style>
    """,
    unsafe_allow_html=True
)


def load_image_html(base_names, img_id, alt_text, placeholder_text):
    base_dir = os.path.dirname(os.path.abspath(__file__))
    exts = ["png", "webp", "avif", "jpg", "jpeg"]
    candidates = []
    for name in base_names:
        for ext in exts:
            candidates.append(f"{name}.{ext}")
            candidates.append(os.path.join("images", f"{name}.{ext}"))

    for rel_path in candidates:
        full_path = os.path.join(base_dir, rel_path)
        if os.path.exists(full_path):
            ext = os.path.splitext(full_path)[1].lower().lstrip(".")
            if ext == "jpg":
                ext = "jpeg"
            with open(full_path, "rb") as img_file:
                b64_data = base64.b64encode(img_file.read()).decode("utf-8")
            return f'<img id="{img_id}" src="data:image/{ext};base64,{b64_data}" alt="{alt_text}" class="couple-photo">'
    return (
        '<div class="couple-photo couple-photo-placeholder">'
        f'<span>{placeholder_text}</span>'
        '</div>'
    )


oil_lamp_html = load_image_html(
    ["oillamp", "Oillamp"],
    "oillamp-img",
    "Baraat Oil Lamp",
    "Upload <b>oillamp.png</b><br>to your GitHub repo root"
)
png1_html = load_image_html(
    ["PNG1", "png1", "PG1", "pg1"],
    "png1-img",
    "Baraat Left Decor",
    "Upload transparent <b>PNG1.png</b><br>(or PG1.png) to repo root"
)
couple2_html = load_image_html(
    ["couple2", "Couple2"],
    "couple2-img",
    "Flower Bouquet",
    "Upload transparent <b>couple2.png</b><br>to your GitHub repo root"
)
couple_html = load_image_html(
    ["couple", "Couple"],
    "couple-img",
    "Velvet Heart Box",
    "Upload transparent <b>couple.png</b><br>to your GitHub repo root"
)
png2_html = load_image_html(
    ["PNG2", "png2"],
    "png2-img",
    "Schedule Left Decor",
    "Upload transparent <b>PNG2.png</b><br>to your GitHub repo root"
)

# HTML, CSS, JS payload for Baraat Card
html_content = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <title>Baraat Invitation</title>
    <link href="https://fonts.googleapis.com/css2?family=Alex+Brush&family=Amiri:wght@700&family=Cinzel+Decorative:wght@700;900&family=Great+Vibes&family=Playfair+Display:ital,wght@0,400;0,600;0,700;1,400&display=swap" rel="stylesheet">
    <style>
        /* --- Shared Responsive Layout Variables --- */
        :root {
            --lamp-w: min(460px, 38vw);
            --png2-w: min(900px, 58vw); /* 2.5x larger scale */
        }

        /* --- Primary Background: Rich Bright Red --- */
        html, body {
            margin: 0; padding: 0;
            overflow-x: clip;
            overscroll-behavior: none;
            touch-action: none;
        }
        body {
            font-family: 'Playfair Display', serif;
            background-color: #c4122e;
            color: #fff8eb;
        }
        #primary-theme-backdrop {
            position: fixed;
            inset: 0;
            z-index: 0;
            pointer-events: none;
            background-color: #c4122e;
            background-image:
                radial-gradient(circle at 50% 30%, rgba(242, 62, 86, 0.85) 0%, rgba(196, 18, 46, 0.55) 55%, rgba(130, 8, 28, 0.78) 100%);
        }

        /* --- Secondary Background: Deep Royal Dark Red --- */
        #secondary-theme-backdrop {
            position: fixed;
            inset: 0;
            z-index: 0;
            pointer-events: none;
            opacity: 0;
            background-color: #2e0309;
            background-image:
                radial-gradient(circle at 50% 28%, rgba(88, 10, 22, 0.65) 0%, transparent 60%),
                radial-gradient(ellipse at center, rgba(46, 3, 9, 0.45) 30%, rgba(20, 1, 4, 0.96) 100%);
            transition: opacity 1.3s ease-in-out;
            will-change: opacity;
        }
        #secondary-theme-backdrop.secondary-active {
            opacity: 1;
        }

        /* --- High-FPS Fixed Parallax Canvases --- */
        .decor-canvas {
            position: fixed;
            top: 0; left: 0;
            width: 100%; height: 100%;
            pointer-events: none;
            opacity: 0;
            transition: opacity 1.8s ease-out;
        }
        #bg-decor-canvas { z-index: 1; }
        #fg-decor-canvas { z-index: 50; }
        .decor-canvas.decor-revealed {
            opacity: 1;
        }

        /* --- WebGL / Canvas Silky Cloth Curtain (Opening) --- */
        #curtain-wrapper {
            position: fixed; top: 0; left: 0; width: 100%; height: 100%;
            z-index: 9999; pointer-events: auto; overflow: hidden;
        }
        #curtain-canvas {
            position: absolute; top: 0; left: 0; width: 100%; height: 100%;
            display: block;
        }

        .open-btn {
            position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%);
            background: linear-gradient(145deg, #fdf8ec, #eadbc0);
            color: #800000;
            padding: 18px 48px; font-size: 38px; cursor: pointer;
            border-radius: 12px; border: 2px solid #d4af37;
            box-shadow: 0 10px 28px rgba(0,0,0,0.55), inset 0 0 10px rgba(212, 175, 55, 0.35);
            z-index: 10000; font-family: 'Great Vibes', cursive;
            transition: opacity 0.6s ease, transform 0.4s cubic-bezier(0.25, 1, 0.5, 1);
            -webkit-tap-highlight-color: transparent;
            user-select: none;
        }
        .open-btn:hover { transform: translate(-50%, -50%) scale(1.08); }
        #curtain-wrapper.opened { pointer-events: none; }
        #curtain-wrapper.opened .open-btn {
            opacity: 0;
            pointer-events: none;
            transform: translate(-50%, -35%) scale(0.75);
        }

        /* --- Post-Curtain Blur-In-Fade-In Reveal --- */
        .content {
            min-height: 100vh;
            padding: 0;
            text-align: center;
            position: relative;
            opacity: 0;
            filter: blur(14px);
            transform: scale(0.98);
            transition: opacity 1.6s ease-out, filter 1.6s ease-out, transform 1.6s ease-out;
        }
        .content.site-revealed {
            opacity: 1;
            filter: blur(0px);
            transform: scale(1);
        }

        /* --- Full-Viewport Auto-Scroll Sections --- */
        .snap-section {
            min-height: 100vh;
            width: 100%;
            box-sizing: border-box;
            padding: 5vh 28px;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            position: relative;
            overflow: hidden;
        }

        /* =========================================================
           GOLDEN SECTION DIVIDERS (6px Metallic Gold + Emblem)
           ========================================================= */
        .gold-section-divider {
            position: absolute;
            bottom: 0;
            left: 0;
            width: 100%;
            height: 6px;
            background: linear-gradient(90deg, 
                transparent 0%, 
                rgba(212, 175, 55, 0.25) 5%, 
                #d4af37 25%, 
                #fff4b8 50%, 
                #d4af37 75%, 
                rgba(212, 175, 55, 0.25) 95%, 
                transparent 100%
            );
            box-shadow: 0 0 16px rgba(245, 211, 118, 0.85), 0 2px 4px rgba(0, 0, 0, 0.45);
            z-index: 25;
            pointer-events: none;
        }
        .gold-section-divider::before {
            content: '❖';
            position: absolute;
            left: 50%;
            top: 50%;
            transform: translate(-50%, -50%);
            color: #fff4b8;
            font-size: 22px;
            line-height: 1;
            text-shadow: 0 0 10px #d4af37, 0 0 16px rgba(255, 244, 184, 0.95);
            background: rgba(60, 4, 12, 0.72);
            border-radius: 50%;
            padding: 2px 7px;
        }

        /* Vertical Golden Side Boundary Lines + Emblem (Looking Forward Section) */
        .gold-vertical-divider {
            position: absolute;
            top: 2%;
            height: 96%;
            width: 6px;
            background: linear-gradient(180deg,
                transparent 0%,
                rgba(212, 175, 55, 0.25) 5%,
                #d4af37 25%,
                #fff4b8 50%,
                #d4af37 75%,
                rgba(212, 175, 55, 0.25) 95%,
                transparent 100%
            );
            box-shadow: 0 0 16px rgba(245, 211, 118, 0.85), 2px 0 4px rgba(0, 0, 0, 0.45);
            z-index: 25;
            pointer-events: none;
        }
        .gold-vertical-divider.left {
            left: clamp(20px, 16vw, 240px);
        }
        .gold-vertical-divider.right {
            right: clamp(20px, 16vw, 240px);
        }
        .gold-vertical-divider::before {
            content: '❖';
            position: absolute;
            left: 50%;
            top: 50%;
            transform: translate(-50%, -50%);
            color: #fff4b8;
            font-size: 22px;
            line-height: 1;
            text-shadow: 0 0 10px #d4af37, 0 0 16px rgba(255, 244, 184, 0.95);
            background: rgba(46, 3, 9, 0.75);
            border-radius: 50%;
            padding: 5px 2px;
        }

        /* --- Part 1 Container (Bright Red Primary Background) --- */
        .part1-container {
            position: relative;
            z-index: 20;
            width: 100%;
            transition: color 0.9s ease-in-out;
        }

        /* Section 0: Bismillah + Translation + Hadees Mubarak */
        .bismillah-wrap {
            width: 100%;
            display: flex;
            justify-content: center;
            margin-bottom: 5vh;
        }
        .bismillah {
            display: inline-block;
            font-family: 'Amiri', 'Traditional Arabic', serif;
            font-size: clamp(1.2rem, 6.2vw, 3.3rem);
            color: #fff3c4;
            text-shadow: 0 3px 14px rgba(55, 0, 10, 0.50);
            opacity: 0;
            filter: blur(12px);
            transform: translateY(24px);
            transition: opacity 1.1s ease-out, filter 1.1s ease-out, transform 1.1s ease-out;
            line-height: 1.5;
            white-space: nowrap;
            direction: rtl;
        }
        .bismillah.visible-up {
            opacity: 1 !important;
            filter: blur(0px) !important;
            transform: translateY(0) !important;
        }

        .type-fade {
            font-size: 1.75rem;
            margin: 0 auto 6vh auto;
            max-width: 760px;
            padding: 0 15px;
            line-height: 1.5;
            font-style: italic;
            color: #fff8eb;
            text-shadow: 0 2px 10px rgba(55, 0, 10, 0.45);
            opacity: 0;
            filter: blur(12px);
            transform: translateY(22px);
            transition: opacity 1.1s ease-out, filter 1.1s ease-out, transform 1.1s ease-out;
            min-height: 54px;
        }
        .type-fade.visible-fade {
            opacity: 1 !important;
            filter: blur(0px) !important;
            transform: translateY(0) !important;
        }

        .hadith-box {
            margin: 0 auto;
            max-width: 760px;
            opacity: 0;
            filter: blur(12px);
            transform: translateY(24px);
            transition: opacity 1.1s ease-out, filter 1.1s ease-out, transform 1.1s ease-out;
        }
        .hadith-arabic {
            font-family: 'Amiri', serif;
            font-size: clamp(1.85rem, 6.5vw, 3.0rem);
            color: #ffe082;
            margin-bottom: 8px;
            line-height: 1.5;
            direction: rtl;
            text-shadow: 0 2px 12px rgba(55, 0, 10, 0.45);
        }
        .hadith-trans {
            font-size: 1.35rem;
            font-style: italic;
            color: #fff4df;
            text-shadow: 0 2px 8px rgba(55, 0, 10, 0.40);
        }

        /* =========================================================
           SECTION 1: BARAAT INVITE
           - Royal Red Curtains + Golden Sparkling Ribbons & Beads
           - Glowing White-Golden Outlines on Inviting Section Text
           - Glowing Rose-Red "cordially invited" + White-Golden Outline
           - BARAAT Centerpiece in Cinzel Decorative + White-Golden Outline
           - PNG1.png & oillamp.png as in Mehndi card
           ========================================================= */
        #sec-baraat-invite {
            align-items: flex-start;
            padding-left: 16vw;
            padding-right: 0;
        }

        /* Seamlessly Feathered Bright Red Blend Shield */
        #baraat-brightred-shield {
            position: absolute;
            left: 0;
            top: 0;
            height: 100%;
            width: calc(100% - var(--lamp-w) * 0.85);
            z-index: 14;
            pointer-events: none;
            background: linear-gradient(to right,
                #c4122e 0%,
                #c4122e calc(100% - 150px),
                rgba(196, 18, 46, 0.85) calc(100% - 90px),
                rgba(196, 18, 46, 0.30) calc(100% - 35px),
                transparent 100%
            );
            -webkit-mask-image: linear-gradient(to right, black calc(100% - 150px), transparent 100%);
            mask-image: linear-gradient(to right, black calc(100% - 150px), transparent 100%);
        }

        #baraat-curtains-canvas,
        #baraat-ribbons-canvas {
            position: absolute;
            inset: 0;
            width: 100%;
            height: 100%;
            pointer-events: none;
        }
        #baraat-curtains-canvas { z-index: 15; }
        #baraat-ribbons-canvas { z-index: 15; }

        .baraat-left-col {
            position: relative;
            z-index: 18;
            width: calc(100vw - var(--lamp-w) - 18vw);
            max-width: 560px;
            display: flex;
            align-items: center;
            justify-content: center;
        }
        .ink-spread-anim {
            clip-path: circle(0% at center);
            filter: blur(14px);
            opacity: 0;
            transition: clip-path 1.8s cubic-bezier(0.25, 1, 0.5, 1), filter 1.4s ease-out, opacity 1.1s ease-in;
            padding: 10px 0;
            width: 100%;
            text-align: center;
        }

        /* Glowing White Text + White-Golden Outlines */
        .sub-header-text {
            font-size: 1.55rem;
            line-height: 1.75;
            position: relative;
            color: #ffffff;
            paint-order: stroke fill;
            -webkit-text-stroke: 2px rgba(255, 232, 145, 0.94);
            text-shadow:
                0 0 8px rgba(255, 255, 255, 0.95),
                0 0 18px rgba(255, 224, 112, 0.95),
                0 0 32px rgba(255, 198, 56, 0.75),
                0 2px 6px rgba(60, 0, 10, 0.45);
        }
        /* Glowing Rose Red Invitation Phrase + White-Golden Outline */
        .cordially-inviting-glow {
            color: #ff033e !important;
            font-weight: 700;
            font-style: italic;
            paint-order: stroke fill;
            -webkit-text-stroke: 2.6px rgba(255, 246, 206, 0.98);
            text-shadow:
                0 0 12px rgba(255, 3, 62, 0.95),
                0 0 24px rgba(255, 224, 130, 0.90),
                0 0 38px rgba(255, 3, 62, 0.65);
        }

        .baraat-title {
            display: block;
            font-family: 'Cinzel Decorative', 'Berkshire Swash', cursive, serif;
            font-weight: 900;
            font-size: clamp(2.6rem, 7.0vw, 4.8rem);
            color: #540510;
            letter-spacing: 6px;
            margin: 16px 0 10px 0;
            line-height: 1.15;
            paint-order: stroke fill;
            -webkit-text-stroke: 3.5px rgba(255, 245, 196, 0.98);
            text-shadow:
                0 0 12px rgba(255, 255, 255, 0.95),
                0 0 24px rgba(255, 220, 105, 0.92),
                0 3px 10px rgba(45, 0, 8, 0.50);
        }
        .of-ellipsis {
            display: block;
            font-size: 1.7rem;
            font-style: italic;
            color: #ffffff;
            paint-order: stroke fill;
            -webkit-text-stroke: 2px rgba(255, 232, 145, 0.94);
            text-shadow:
                0 0 8px rgba(255, 255, 255, 0.95),
                0 0 18px rgba(255, 224, 112, 0.95),
                0 0 32px rgba(255, 198, 56, 0.75);
        }

        /* --- Detailed Blooming Garden Sequence --- */
        .garden-container { display: flex; justify-content: center; gap: 76px; margin-top: 24px; height: 120px; }
        .plant { position: relative; display: flex; flex-direction: column; align-items: center; justify-content: flex-end; }
        .flower { font-size: 4.8rem; display: flex; align-items: center; justify-content: center; }
        .butterfly { font-size: 2.5rem; position: absolute; bottom: 20px; opacity: 0; transition: bottom 1.5s ease-in-out, opacity 1.5s ease-in-out; z-index: 10; }

        .visible-ink .ink-spread-anim { opacity: 1; clip-path: circle(150% at center); filter: blur(0px); }
        .visible-ink .butterfly { bottom: 90px; opacity: 1; transition-delay: 1.8s; animation: hoverfly 2.5s infinite ease-in-out alternate 3.3s; }
        .plant.delayed .butterfly { transition-delay: 2.2s; animation-delay: 3.7s; }

        .flower-layer-1, .flower-layer-2, .flower-layer-3, .flower-center {
            transform-origin: 16px 16px;
            transform: scale(0);
        }

        .visible-ink .flower-layer-1 { animation: bloomLayer 1.5s cubic-bezier(0.34, 1.56, 0.64, 1) forwards 0.7s; }
        .visible-ink .flower-layer-2 { animation: bloomLayer 1.5s cubic-bezier(0.34, 1.56, 0.64, 1) forwards 1.0s; }
        .visible-ink .flower-layer-3 { animation: bloomLayer 1.5s cubic-bezier(0.34, 1.56, 0.64, 1) forwards 1.3s; }
        .visible-ink .flower-center { animation: bloomLayer 1.2s cubic-bezier(0.34, 1.56, 0.64, 1) forwards 1.6s; }
        .visible-ink .flower svg { animation: continuousBloom 4s infinite alternate ease-in-out 3.1s; }

        .plant.delayed .flower-layer-1 { animation-delay: 1.1s; }
        .plant.delayed .flower-layer-2 { animation-delay: 1.4s; }
        .plant.delayed .flower-layer-3 { animation-delay: 1.7s; }
        .plant.delayed .flower-center { animation-delay: 2.0s; }
        .plant.delayed .flower svg { animation-delay: 3.5s; }

        @keyframes bloomLayer { 0% { transform: scale(0) rotate(-15deg); } 100% { transform: scale(1) rotate(0deg); } }
        @keyframes continuousBloom { 0% { transform: scale(1) rotate(-3deg); } 100% { transform: scale(1.08) rotate(3deg); } }
        @keyframes hoverfly { 0% { transform: translateY(0) translateX(0) rotate(-10deg); } 100% { transform: translateY(-15px) translateX(15px) rotate(15deg); } }

        /* oillamp.png */
        .oillamp-wrap {
            position: absolute;
            right: 0;
            top: 0;
            bottom: 0;
            width: var(--lamp-w);
            height: 100%;
            z-index: 12;
            pointer-events: none;
            opacity: 0;
            transform: translate3d(-100%, 0, 0);
            will-change: transform, opacity;
        }
        .oillamp-wrap .couple-photo {
            width: 100%;
            height: 100%;
            object-fit: cover;
            object-position: right center;
        }

        /* PNG1.png */
        .png1-invite-wrap {
            position: absolute;
            left: 0;
            top: 50%;
            width: min(290px, 22vw);
            height: 420px;
            z-index: 16;
            pointer-events: none;
            opacity: 0;
            transform: translate3d(-115%, -50%, 0) rotate(-15deg);
            will-change: transform, opacity;
        }

        /* =========================================================
           PART 2 SECTION (Dark Red Secondary Theme)
           ========================================================= */
        #part2-section {
            position: relative;
            z-index: 12;
            width: 100%;
            color: #fdf5e6;
        }

        /* Section 2: Lineage Section (Name Reveal Animation Removed, Both Pictures Kept) */
        .couple-stage-layout {
            width: 100%;
            display: flex;
            align-items: center;
            justify-content: center;
            position: relative;
        }
        .lineage-details {
            position: relative;
            z-index: 18;
            max-width: 660px;
            padding: 16px 10px;
            margin: 0 auto;
            opacity: 0;
            filter: blur(12px);
            transform: translateY(24px);
            transition: opacity 1.15s ease-out, filter 1.15s ease-out, transform 1.15s ease-out;
        }
        .lineage-label {
            font-size: 1.55rem;
            font-style: italic;
            color: #f4e8d3;
            margin-bottom: 10px;
            text-shadow: 0 2px 10px rgba(0, 0, 0, 0.50);
        }
        .lineage-name {
            font-family: 'Playfair Display', serif;
            font-weight: 700;
            font-size: clamp(1.65rem, 4.4vw, 2.55rem);
            color: #fbe59c;
            line-height: 1.35;
            margin: 4px 0;
            text-shadow: 0 3px 14px rgba(0, 0, 0, 0.60);
        }
        .lineage-and {
            font-family: 'Great Vibes', cursive;
            font-size: 2.35rem;
            color: #f5d376;
            margin: 6px 0;
            text-shadow: 0 2px 10px rgba(0, 0, 0, 0.50);
        }

        .couple-photo-wrap-2 {
            position: absolute;
            left: 0;
            top: 50%;
            width: 340px;
            height: 453px;
            z-index: 14;
            pointer-events: none;
            opacity: 0;
            transform: translate3d(-115%, -50%, 0) rotate(20deg);
            will-change: transform, opacity;
        }
        .couple-photo-wrap {
            position: absolute;
            right: 0;
            top: 50%;
            width: 374px;
            height: 667px;
            z-index: 14;
            pointer-events: none;
            opacity: 0;
            transform: translate3d(105%, -50%, 0);
            will-change: transform, opacity;
        }

        .couple-photo {
            width: 100%;
            height: 100%;
            object-fit: contain;
            display: block;
        }
        .couple-photo-placeholder {
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 20px;
            box-sizing: border-box;
            text-align: center;
            color: #fbe59c;
            font-size: 1rem;
            line-height: 1.55;
            border-radius: 18px;
            border: 1.5px dashed rgba(245, 211, 118, 0.55);
            background: rgba(46, 3, 9, 0.55);
        }

        /* Section 3: Looking Forward */
        .looking-forward-box {
            max-width: 720px;
            padding: 0 26px;
            margin: 0 auto;
            opacity: 0;
            filter: blur(12px);
            transform: translateY(24px);
            transition: opacity 1.15s ease-out, filter 1.15s ease-out, transform 1.15s ease-out;
            line-height: 1.72;
            font-size: 1.22rem;
            color: #f4e8d3;
            position: relative;
            z-index: 18;
        }
        .looking-forward-heading {
            font-family: 'Great Vibes', cursive;
            font-size: clamp(2.5rem, 6.2vw, 3.2rem);
            color: #fbe59c;
            margin: 0 0 14px 0;
            text-shadow: 0 2px 10px rgba(0, 0, 0, 0.45);
        }
        .looking-forward-name {
            font-weight: 600;
            color: #fff9ed;
            margin: 3px 0;
            text-shadow: 0 1px 6px rgba(0, 0, 0, 0.40);
        }

        /* =========================================================
           SECTION 4: BARAAT SCHEDULE (PNG2.png 2.5x LARGER Left + Table Right)
           ========================================================= */
        #sec-schedule {
            align-items: flex-end;
            padding-left: 0;
            padding-right: 6vw;
        }

        #schedule-darkred-shield {
            position: absolute;
            right: 0;
            top: 0;
            height: 100%;
            width: calc(100% - var(--png2-w) * 0.85);
            z-index: 14;
            pointer-events: none;
            background: linear-gradient(to left,
                #2e0309 0%,
                #2e0309 calc(100% - 150px),
                rgba(46, 3, 9, 0.85) calc(100% - 90px),
                rgba(46, 3, 9, 0.30) calc(100% - 35px),
                transparent 100%
            );
            -webkit-mask-image: linear-gradient(to left, black calc(100% - 150px), transparent 100%);
            mask-image: linear-gradient(to left, black calc(100% - 150px), transparent 100%);
            opacity: 0;
            transition: opacity 1.3s ease-in-out;
        }
        body.on-secondary-theme #schedule-darkred-shield {
            opacity: 1;
        }

        .png2-schedule-wrap {
            position: absolute;
            left: 0;
            top: 50%;
            width: var(--png2-w);
            height: min(1200px, 92vh);
            z-index: 12;
            pointer-events: none;
            opacity: 0;
            transform: translate3d(100%, -50%, 0) rotate(12deg);
            will-change: transform, opacity;
        }
        .png2-schedule-wrap .couple-photo {
            width: 100%;
            height: 100%;
            object-fit: contain;
            object-position: left center;
        }

        .schedule-box {
            position: relative;
            z-index: 18;
            width: calc(100vw - var(--png2-w) - 6vw);
            max-width: 680px;
            margin-left: auto;
            opacity: 0; filter: blur(12px); transform: translateY(28px);
            transition: opacity 1.15s ease-out, filter 1.15s ease-out, transform 1.15s ease-out;
            background: rgba(26, 2, 6, 0.72);
            padding: 26px 24px 30px 24px;
            border-radius: 15px;
            border: 2px dashed rgba(245, 211, 118, 0.65);
            box-shadow: 0 14px 36px rgba(0, 0, 0, 0.45);
            box-sizing: border-box;
        }
        .table-slide-bar {
            display: none;
            align-items: center;
            justify-content: space-between;
            gap: 10px;
            margin-bottom: 14px;
            padding: 6px 10px;
            background: rgba(245, 211, 118, 0.10);
            border-radius: 999px;
            border: 1px solid rgba(245, 211, 118, 0.35);
        }
        .table-slide-bar.needs-scroll {
            display: flex;
        }
        .slide-arrow-btn {
            min-width: 44px;
            height: 44px;
            border-radius: 50%;
            border: 1.5px solid #f5d376;
            background: rgba(46, 3, 9, 0.95);
            color: #fbe59c;
            font-size: 1.2rem;
            line-height: 1;
            cursor: pointer;
            display: flex;
            align-items: center;
            justify-content: center;
            transition: opacity 0.25s ease, transform 0.2s ease, background 0.2s ease;
            -webkit-tap-highlight-color: transparent;
            user-select: none;
        }
        .slide-arrow-btn:active {
            transform: scale(0.92);
            background: rgba(245, 211, 118, 0.25);
        }
        .slide-arrow-btn.at-edge {
            opacity: 0.30;
            cursor: default;
            animation: none !important;
        }
        .slide-arrow-btn.nudge-right:not(.at-edge) {
            animation: arrowNudgeR 1.6s infinite ease-in-out;
        }
        @keyframes arrowNudgeR {
            0%, 100% { transform: translateX(0px); }
            50% { transform: translateX(4px); }
        }
        .slide-bar-label {
            font-size: 0.95rem;
            font-style: italic;
            color: #fbe59c;
            letter-spacing: 0.3px;
        }
        .table-scroll-wrap {
            width: 100%;
            overflow-x: auto;
            scroll-behavior: smooth;
            -webkit-overflow-scrolling: touch;
            touch-action: pan-x;
        }
        table { width: 100%; border-collapse: collapse; min-width: 460px; }
        th, td { padding: 15px 12px; text-align: center; border-bottom: 1px solid rgba(253, 245, 230, 0.22); }
        th { font-family: 'Great Vibes', cursive; font-size: 2rem; color: #f5d376; border-bottom: 2px solid rgba(245, 211, 118, 0.55); }
        td { font-size: 1.12rem; color: #fdf5e6; }
        #schedule-table tbody tr:last-child td { border-bottom: none; }
        .venue-sub { font-size: 0.9rem; color: #e2d8c5; }

        /* Section 5: RSVP Page + Footer Quote */
        .rsvp-box {
            max-width: 720px;
            margin: 0 auto 6vh auto;
            opacity: 0;
            filter: blur(12px);
            transform: translateY(24px);
            transition: opacity 1.15s ease-out, filter 1.15s ease-out, transform 1.15s ease-out;
            line-height: 1.85;
            font-size: 1.25rem;
            color: #f4e8d3;
        }
        .rsvp-heading {
            font-family: 'Great Vibes', cursive;
            font-size: 2.5rem;
            color: #f5d376;
            margin: 16px 0 6px 0;
            text-shadow: 0 2px 8px rgba(0, 0, 0, 0.45);
        }
        .rsvp-detail {
            font-weight: 600;
            color: #fff9ed;
            margin: 3px 0;
        }
        .rsvp-phone {
            color: #fbe59c;
            text-decoration: none;
            border-bottom: 1px dotted rgba(251, 229, 156, 0.5);
        }

        .footer-text {
            font-size: 1.5rem;
            opacity: 0; filter: blur(12px); transform: translateY(24px);
            transition: opacity 1.15s ease-out 0.18s, filter 1.15s ease-out 0.18s, transform 1.15s ease-out 0.18s;
            padding-bottom: 40px;
            font-style: italic;
            color: #fbe59c;
            font-weight: bold;
            max-width: 750px;
            margin: 0 auto;
            text-shadow: 0 2px 10px rgba(0, 0, 0, 0.45);
        }

        /* --- Interactive Trigger Class (for Garden SVGs) --- */
        .interactive-emoji { display: inline-block; cursor: pointer; user-select: none; -webkit-tap-highlight-color: transparent; }
        .pop-anim { animation: clickPop 0.6s cubic-bezier(0.175, 0.885, 0.32, 1.275) !important; }
        @keyframes clickPop {
            0% { transform: scale(1) rotate(0deg); filter: brightness(1); }
            30% { transform: scale(1.6) rotate(15deg); filter: brightness(1.2); }
            70% { transform: scale(1.6) rotate(-15deg); filter: brightness(1.2); }
            100% { transform: scale(1) rotate(0deg); filter: brightness(1); }
        }

        /* --- Garden Butterfly Wing Flapping --- */
        .bf-flap-anim { animation: bfWing 0.3s infinite alternate ease-in-out; transform-origin: 16px 16px; }
        @keyframes bfWing { 0% { transform: scaleX(1); } 100% { transform: scaleX(0.25); } }

        .visible-up { opacity: 1 !important; filter: blur(0px) !important; transform: translateY(0) !important; }
/* --- Animated "Scroll down ↓" Section Guide --- */
        .section-scroll-hint {
            position: absolute;
            bottom: 18px;
            left: 50%;
            transform: translateX(-50%);
            display: flex;
            flex-direction: column;
            align-items: center;
            gap: 1px;
            font-size: 0.76rem;
            font-weight: 600;
            letter-spacing: 2px;
            text-transform: uppercase;
            font-style: italic;
            cursor: pointer;
            z-index: 26;
            user-select: none;
            -webkit-tap-highlight-color: transparent;
            animation: scrollGuideBounce 2.2s infinite ease-in-out;
            transition: opacity 0.3s ease;
        }
        .section-scroll-hint .scroll-arrow {
            font-size: 4.15rem;
            line-height: 1;
        }
        @keyframes scrollGuideBounce {
            0%, 100% { transform: translate(-50%, 0); }
            50% { transform: translate(-50%, 6px); }
        }

        /* High-contrast colors for both light & dark themes */
        #part1-wrapper .section-scroll-hint {
            color: #ffeaa7;
            text-shadow: 0 1px 4px rgba(45, 10, 0, 0.85), 0 0 10px rgba(212, 175, 55, 0.7);
        }
        #part2-section .section-scroll-hint {
            color: #fbe59c;
            text-shadow: 0 2px 8px rgba(0, 0, 0, 0.75);
        }
        /* =========================================
           MOBILE & TABLET RESPONSIVENESS
           ========================================= */
        @media (max-width: 960px) {
            :root {
                --lamp-w: 32vw;
                --png2-w: 92vw;
            }
            #sec-baraat-invite {
                padding-left: 5vw;
            }
            #baraat-brightred-shield {
                width: calc(100% - 30vw);
                -webkit-mask-image: linear-gradient(to right, black calc(100% - 40px), transparent 100%);
                mask-image: linear-gradient(to right, black calc(100% - 40px), transparent 100%);
            }
            .baraat-left-col {
                width: 65vw;
                margin-bottom: 16vh;
            }
            /* oillamp.png: Anchored in right 30% area with centered focal point */
            .oillamp-wrap {
                right: 0;
                width: 32vw;
                height: 100%;
            }
            .oillamp-wrap .couple-photo {
                object-fit: cover;
                object-position: center center !important;
            }
            .png1-invite-wrap {
                top: auto;
                bottom: 1.5vh;
                left: 0;
                width: 42vw;
                height: auto;
                aspect-ratio: 3 / 4;
            }

            /* Section 2 (Lineage + couple2.png & couple.png) */
            .lineage-details {
                margin-bottom: 18vh;
            }
            .couple-photo-wrap {
                top: auto;
                bottom: -3vh;
                right: 0;
                width: min(230px, 55vw);
                height: auto;
                aspect-ratio: 374 / 667;
            }
            .couple-photo-wrap-2 {
                top: auto;
                bottom: 2vh;
                left: 0;
                width: min(195px, 46vw);
                height: auto;
                aspect-ratio: 3 / 4;
            }

            /* Section 3 (Looking Forward vertical lines) */
            .gold-vertical-divider.left { left: 12px; }
            .gold-vertical-divider.right { right: 12px; }
            .looking-forward-box { padding: 0 22px; }

            /* Section 4 (Schedule + 2.5x Larger PNG2.png) */
            #sec-schedule {
                padding-right: 4vw;
            }
            #schedule-darkred-shield {
                width: calc(100% - 45vw);
            }
            .png2-schedule-wrap {
                height: min(650px, 68vh);
            }
            .schedule-box {
                width: 100%;
                max-width: 760px;
            }
        }

        @media (max-width: 768px) {
            .snap-section { padding: 4vh 22px; }
            #sec-baraat-invite { padding: 4vh 0 4vh 5vw; }
            #sec-schedule { padding: 4vh 4vw; }

            .bismillah, .type-fade, .hadith-box, .lineage-details, .looking-forward-box, .schedule-box, .rsvp-box, .footer-text {
                filter: blur(5px);
            }
            .lineage-details {
                padding: 6px 10px;
                margin-bottom: 20vh;
            }
            .ink-spread-anim {
                filter: blur(6px);
            }

            /* oillamp.png: Mobile 30% right area, displaying central part of picture */
            .oillamp-wrap {
                right: 0;
                width: 32vw;
                height: 100%;
            }
            .oillamp-wrap .couple-photo {
                object-fit: cover;
                object-position: center center !important;
            }

            .type-fade { font-size: 1.35rem !important; margin-bottom: 4.5vh; }
            .hadith-trans { font-size: 1.15rem; }
            .sub-header-text {
                font-size: 1.05rem;
                line-height: 1.55;
                -webkit-text-stroke: 1.3px rgba(255, 232, 145, 0.94);
            }
            .cordially-inviting-glow {
                -webkit-text-stroke: 1.6px rgba(255, 246, 206, 0.98);
            }
            .baraat-title {
                font-size: clamp(2.0rem, 8.5vw, 2.7rem);
                letter-spacing: 3px;
                margin: 12px 0 6px 0;
                -webkit-text-stroke: 2.5px rgba(255, 245, 196, 0.98);
            }
            .of-ellipsis {
                font-size: 1.15rem;
                -webkit-text-stroke: 1.3px rgba(255, 232, 145, 0.94);
            }
            .garden-container { gap: 18px; height: 82px; margin-top: 14px; }
            .flower { font-size: 3.2rem; }
            .butterfly { font-size: 1.7rem; }
            .visible-ink .butterfly { bottom: 62px; }

            .lineage-label { font-size: 1.2rem; }
            .lineage-name { font-size: clamp(1.35rem, 5.2vw, 1.85rem); }
            .lineage-and { font-size: 1.9rem; }
            .couple-photo-wrap { bottom: -4vh; width: min(215px, 54vw); }
            .couple-photo-wrap-2 { bottom: 1.5vh; width: min(170px, 42vw); }

            .looking-forward-box {
                font-size: 1.06rem;
                line-height: 1.62;
                padding: 0 18px;
            }
            .gold-vertical-divider.left { left: 10px; }
            .gold-vertical-divider.right { right: 10px; }

            /* --- DEDICATED MOBILE SCHEDULE UI --- */
            .schedule-box {
                padding: 16px 12px;
            }
            .table-slide-bar,
            .table-slide-bar.needs-scroll {
                display: none !important;
            }
            .table-scroll-wrap {
                overflow-x: visible;
                touch-action: none;
            }
            #schedule-table,
            #schedule-table tbody,
            #schedule-table tr,
            #schedule-table td {
                display: block;
                width: 100%;
                min-width: 0 !important;
                box-sizing: border-box;
            }
            #schedule-table thead {
                display: none;
            }
            #schedule-table tbody tr {
                padding: 4px 2px;
            }
            #schedule-table tbody td {
                border-bottom: none !important;
                padding: 3px 0;
                text-align: center;
            }
            #schedule-table tbody td:nth-child(1) {
                font-size: 1.25rem;
                letter-spacing: 1.5px;
                color: #fbe59c;
                margin-bottom: 6px;
            }
            #schedule-table tbody td:nth-child(2) {
                font-size: 0.94rem;
                color: #fdf5e6;
            }
            #schedule-table tbody td:nth-child(3) {
                font-size: 0.94rem;
                font-weight: 600;
                color: #f5d376;
            }
            #schedule-table tbody td:nth-child(4) {
                font-size: 0.88rem;
                color: #f4e8d3;
                line-height: 1.4;
                margin-top: 3px;
            }

            .rsvp-box { font-size: 1.1rem; }
            .rsvp-heading { font-size: 2rem; }
            .footer-text { font-size: 1.2rem; }
            .open-btn { font-size: 28px; padding: 14px 36px; }
        }

        @media (max-width: 480px) {
            .type-fade { font-size: 1.2rem !important; }
            .sub-header-text { font-size: 0.96rem; }
            .baraat-title { font-size: 1.85rem; letter-spacing: 2px; }
            .garden-container { gap: 14px; height: 74px; }
            .flower { font-size: 2.8rem; }
            .butterfly { font-size: 1.5rem; }
            .oillamp-wrap { width: 32vw; }
            .png1-invite-wrap { width: 40vw; }
            .couple-photo-wrap { width: min(195px, 52vw); }
            .couple-photo-wrap-2 { width: min(155px, 40vw); }
            .looking-forward-box {
                font-size: 0.98rem;
                line-height: 1.55;
                padding: 0 16px;
            }
        }
    </style>
</head>
<body>

    <!-- MASTER SVG DEFINITIONS (Used for Garden) -->
    <svg width="0" height="0" style="position:absolute; pointer-events: none;">
      <defs>
        <g id="svg-butterfly">
            <g class="bf-flap-anim">
                <path d="M 15 16 C 5 4 0 10 7 16 C 0 22 5 28 15 16 Z" />
                <path d="M 17 16 C 27 4 32 10 25 16 C 32 22 27 28 17 16 Z" />
            </g>
            <rect x="15" y="8" width="2" height="16" rx="1" fill="#4a3b32"/>
        </g>
      </defs>
    </svg>

    <!-- Primary Bright Red Backdrop + Dark Red Secondary Theme Backdrop -->
    <div id="primary-theme-backdrop"></div>
    <div id="secondary-theme-backdrop"></div>

    <!-- 60fps Pre-Baked Canvases: Background Sprites + Foreground Cannons -->
    <canvas id="bg-decor-canvas" class="decor-canvas"></canvas>
    <canvas id="fg-decor-canvas" class="decor-canvas"></canvas>

    <!-- Red Glossy Silky Cloth Curtains -->
    <div id="curtain-wrapper">
       <canvas id="curtain-canvas"></canvas>
       <div class="open-btn" onclick="openCurtains()">Open</div>
    </div>

    <!-- Website Content -->
    <div class="content" id="main-content">

       <!-- PART 1: Bright Red Primary Theme -->
       <div id="part1-wrapper" class="part1-container">
           <!-- SECTION 0: Bismillah + Translation + Hadees Mubarak -->
           <section id="sec-bismillah" class="snap-section">
               <div class="bismillah-wrap">
                   <div class="bismillah obs fade-up">۞بِسْـــمِ اللّٰهِ الرَّحْمٰـــنِ الرَّحِيْـــمِ۞</div>
               </div>

               <div class="header-text obs type-fade" data-text="&quot;In the name of Allah, the Most Gracious, the Most Merciful&quot;"></div>

               <div class="hadith-box obs fade-up">
                   <div class="hadith-arabic">النِّكَاحُ مِنْ سُنَّتِي</div>
                   <div class="hadith-trans">"Nikah is my Sunnah" — (Sahih Muslim)</div>
               </div>
<div class="section-scroll-hint" onclick="stepSection(1)">
                   <span>Scroll down</span>
                   <span class="scroll-arrow">↓</span>
               </div>
               <div class="gold-section-divider"></div>
               <div class="gold-section-divider"></div>
           </section>

           <!-- SECTION 1: Baraat Invite -->
           <section id="sec-baraat-invite" class="snap-section">
               <!-- oillamp.png in 30% right area, centered focus on mobile -->
               <div id="oillamp-wrap" class="oillamp-wrap">
                   __OIL_LAMP_HTML__
               </div>

               <!-- Seamlessly Feathered Bright Red Shield covering left of oillamp.png -->
               <div id="baraat-brightred-shield"></div>

               <!-- Royal Red Silky Curtains + Golden Sparkling Ribbons & Beads -->
               <canvas id="baraat-curtains-canvas"></canvas>
               <canvas id="baraat-ribbons-canvas"></canvas>

               <!-- PNG1.png sliding in from LEFT side with dynamic rotating tilt entrance -->
               <div id="png1-wrap" class="png1-invite-wrap">
                   __PNG1_HTML__
               </div>

               <!-- Left-side Glowing White-Golden Outlined Invitation Text -->
               <div class="baraat-left-col obs ink-trigger">
                   <div class="ink-spread-anim">
                       <div class="sub-header-text">
                           You are <span class="cordially-inviting-glow">cordially invited</span> to the event of
                           <span class="baraat-title">BARAAT</span>
                           <span class="of-ellipsis">of...</span>
                       </div>

                       <div class="garden-container">
                           <div class="plant">
                               <div class="butterfly">
                                   <span class="interactive-emoji">
                                       <svg viewBox="0 0 32 32" width="1em" height="1em" fill="#00bfff"><use href="#svg-butterfly" /></svg>
                                   </span>
                               </div>
                               <div class="flower">
                                   <span class="interactive-emoji">
                                       <svg viewBox="0 0 32 32" width="1em" height="1em" fill="#ffb6c1" style="overflow: visible;">
                                           <g class="flower-layer-1" stroke="#ffffff" stroke-width="0.5">
                                               <path d="M 16 16 C 4 10 6 -2 16 2 C 26 -2 28 10 16 16 Z" fill="currentColor"/>
                                               <path d="M 16 16 C 4 10 6 -2 16 2 C 26 -2 28 10 16 16 Z" transform="rotate(72 16 16)" fill="currentColor"/>
                                               <path d="M 16 16 C 4 10 6 -2 16 2 C 26 -2 28 10 16 16 Z" transform="rotate(144 16 16)" fill="currentColor"/>
                                               <path d="M 16 16 C 4 10 6 -2 16 2 C 26 -2 28 10 16 16 Z" transform="rotate(216 16 16)" fill="currentColor"/>
                                               <path d="M 16 16 C 4 10 6 -2 16 2 C 26 -2 28 10 16 16 Z" transform="rotate(288 16 16)" fill="currentColor"/>
                                           </g>
                                           <g class="flower-layer-2" fill="#ffffff" opacity="0.4" transform="rotate(36 16 16)">
                                               <path d="M 16 16 C 6 12 8 2 16 5 C 24 2 26 12 16 16 Z" />
                                               <path d="M 16 16 C 6 12 8 2 16 5 C 24 2 26 12 16 16 Z" transform="rotate(72 16 16)" />
                                               <path d="M 16 16 C 6 12 8 2 16 5 C 24 2 26 12 16 16 Z" transform="rotate(144 16 16)" />
                                               <path d="M 16 16 C 6 12 8 2 16 5 C 24 2 26 12 16 16 Z" transform="rotate(216 16 16)" />
                                               <path d="M 16 16 C 6 12 8 2 16 5 C 24 2 26 12 16 16 Z" transform="rotate(288 16 16)" />
                                           </g>
                                           <g class="flower-layer-3" fill="#ffffff" opacity="0.6">
                                               <path d="M 16 16 C 10 14 11 6 16 8 C 21 6 22 14 16 16 Z" />
                                               <path d="M 16 16 C 10 14 11 6 16 8 C 21 6 22 14 16 16 Z" transform="rotate(72 16 16)" />
                                               <path d="M 16 16 C 10 14 11 6 16 8 C 21 6 22 14 16 16 Z" transform="rotate(144 16 16)" />
                                               <path d="M 16 16 C 10 14 11 6 16 8 C 21 6 22 14 16 16 Z" transform="rotate(216 16 16)" />
                                               <path d="M 16 16 C 10 14 11 6 16 8 C 21 6 22 14 16 16 Z" transform="rotate(288 16 16)" />
                                           </g>
                                           <g class="flower-center">
                                               <circle cx="16" cy="16" r="3" fill="#b31b34" />
                                               <circle cx="16" cy="16" r="1.5" fill="#fff" opacity="0.8"/>
                                           </g>
                                       </svg>
                                   </span>
                               </div>
                           </div>
                           <div class="plant delayed">
                               <div class="butterfly">
                                   <span class="interactive-emoji">
                                       <svg viewBox="0 0 32 32" width="1em" height="1em" fill="#ffdab9"><use href="#svg-butterfly" /></svg>
                                   </span>
                               </div>
                               <div class="flower">
                                   <span class="interactive-emoji">
                                       <svg viewBox="0 0 32 32" width="1em" height="1em" fill="#ffe07d" style="overflow: visible;">
                                           <g class="flower-layer-1" stroke="#ffffff" stroke-width="0.5">
                                               <path d="M 16 16 C 4 10 6 -2 16 2 C 26 -2 28 10 16 16 Z" fill="currentColor"/>
                                               <path d="M 16 16 C 4 10 6 -2 16 2 C 26 -2 28 10 16 16 Z" transform="rotate(72 16 16)" fill="currentColor"/>
                                               <path d="M 16 16 C 4 10 6 -2 16 2 C 26 -2 28 10 16 16 Z" transform="rotate(144 16 16)" fill="currentColor"/>
                                               <path d="M 16 16 C 4 10 6 -2 16 2 C 26 -2 28 10 16 16 Z" transform="rotate(216 16 16)" fill="currentColor"/>
                                               <path d="M 16 16 C 4 10 6 -2 16 2 C 26 -2 28 10 16 16 Z" transform="rotate(288 16 16)" fill="currentColor"/>
                                           </g>
                                           <g class="flower-layer-2" fill="#ffffff" opacity="0.4" transform="rotate(36 16 16)">
                                               <path d="M 16 16 C 6 12 8 2 16 5 C 24 2 26 12 16 16 Z" />
                                               <path d="M 16 16 C 6 12 8 2 16 5 C 24 2 26 12 16 16 Z" transform="rotate(72 16 16)" />
                                               <path d="M 16 16 C 6 12 8 2 16 5 C 24 2 26 12 16 16 Z" transform="rotate(144 16 16)" />
                                               <path d="M 16 16 C 6 12 8 2 16 5 C 24 2 26 12 16 16 Z" transform="rotate(216 16 16)" />
                                               <path d="M 16 16 C 6 12 8 2 16 5 C 24 2 26 12 16 16 Z" transform="rotate(288 16 16)" />
                                           </g>
                                           <g class="flower-layer-3" fill="#ffffff" opacity="0.6">
                                               <path d="M 16 16 C 10 14 11 6 16 8 C 21 6 22 14 16 16 Z" />
                                               <path d="M 16 16 C 10 14 11 6 16 8 C 21 6 22 14 16 16 Z" transform="rotate(72 16 16)" />
                                               <path d="M 16 16 C 10 14 11 6 16 8 C 21 6 22 14 16 16 Z" transform="rotate(144 16 16)" />
                                               <path d="M 16 16 C 10 14 11 6 16 8 C 21 6 22 14 16 16 Z" transform="rotate(216 16 16)" />
                                               <path d="M 16 16 C 10 14 11 6 16 8 C 21 6 22 14 16 16 Z" transform="rotate(288 16 16)" />
                                           </g>
                                           <g class="flower-center">
                                               <circle cx="16" cy="16" r="3" fill="#b31b34" />
                                               <circle cx="16" cy="16" r="1.5" fill="#fff" opacity="0.8"/>
                                           </g>
                                       </svg>
                                   </span>
                               </div>
                           </div>
                       </div>
                   </div>
               </div>
<div class="section-scroll-hint" onclick="stepSection(1)">
                   <span>Scroll down</span>
                   <span class="scroll-arrow">↓</span>
               </div>
               <div class="gold-section-divider"></div>
               <div class="gold-section-divider"></div>
           </section>
       </div>

       <!-- PART 2: Dark Red Secondary Theme -->
       <div id="part2-section">
           <!-- SECTION 2: Lineage (No Name Reveal Pop-up, Separate Lines + Both Pictures Kept) -->
           <section id="sec-lineage" class="snap-section">
               <div id="couple-stage-wrap" class="couple-stage-layout">
                   <div id="lineage-details" class="lineage-details obs fade-up">
                       <div class="lineage-label">Grand-Daughter of</div>
                       <div class="lineage-name">Haji Mukhtar Ahmed (Late)</div>
                       <div class="lineage-and">and</div>
                       <div class="lineage-label">Daughter of</div>
                       <div class="lineage-name">Mr. Ahmer Mukhtar (Late)</div>
                   </div>
               </div>
               <div id="couple-photo-wrap-2" class="couple-photo-wrap-2">
                   __COUPLE2_HTML__
               </div>
               <div id="couple-photo-wrap" class="couple-photo-wrap">
                   __COUPLE_HTML__
               </div>
<div class="section-scroll-hint" onclick="stepSection(1)">
                   <span>Scroll down</span>
                   <span class="scroll-arrow">↓</span>
               </div>
               <div class="gold-section-divider"></div>
               <div class="gold-section-divider"></div>
           </section>

           <!-- SECTION 3: Looking Forward (Boundaried Left & Right with Vertical Golden Lines + Emblem) -->
           <section id="sec-looking-forward" class="snap-section">
               <div class="gold-vertical-divider left"></div>
               <div class="gold-vertical-divider right"></div>

               <div class="looking-forward-box obs fade-up">
                   <div class="looking-forward-heading">Looking Forward:</div>
                   <div class="looking-forward-name">M. Ali Ahmer</div>
                   <div class="looking-forward-name">M. Umer Mukhtar</div>
                   <div class="looking-forward-name">M. Abdul Rashid Afzal</div>
                   <div class="looking-forward-name">M. Ghulam Dastageer Chohan</div>
                   <div class="looking-forward-name">M. Amjad Chohan</div>
                   <div class="looking-forward-name">M. Asif Mukhtar</div>
                   <div class="looking-forward-name">M. Shahzad Rashid</div>
                   <div class="looking-forward-name">M. Shahbaz Rashid</div>
                   <div class="looking-forward-name">M. Farooq Arshad</div>
                   <div class="looking-forward-name">M. Ahsan Rashid</div>
                   <div class="looking-forward-name looking-forward-cousins">Along with M.Qaisar Mukhtar and Brothers</div>
               </div>
<div class="section-scroll-hint" onclick="stepSection(1)">
                   <span>Scroll down</span>
                   <span class="scroll-arrow">↓</span>
               </div>
               <div class="gold-section-divider"></div>
               <div class="gold-section-divider"></div>
           </section>

           <!-- SECTION 4: Baraat Schedule (PNG2.png 2.5x LARGER Left Behind Feathered Shield + Schedule Table Right!) -->
           <section id="sec-schedule" class="snap-section">
               <div id="png2-wrap" class="png2-schedule-wrap">
                   __PNG2_HTML__
               </div>
               <!-- Seamlessly Feathered Dark Red Shield -->
               <div id="schedule-darkred-shield"></div>

               <div class="schedule-box obs fade-up">
                   <div id="table-slide-bar" class="table-slide-bar">
                       <button id="slide-left-btn" class="slide-arrow-btn at-edge" type="button" aria-label="Slide table left" onclick="slideSchedule(-180, event)">◀</button>
                       <span class="slide-bar-label">Slide or tap arrows for full details</span>
                       <button id="slide-right-btn" class="slide-arrow-btn nudge-right" type="button" aria-label="Slide table right" onclick="slideSchedule(180, event)">▶</button>
                   </div>
                   <div id="schedule-scroll-wrap" class="table-scroll-wrap">
                       <table id="schedule-table">
                           <thead>
                               <tr><th>Event</th><th>Date</th><th>Time</th><th>Location</th></tr>
                           </thead>
                           <tbody>
                               <tr>
                                   <td><b>BARAAT</b></td>
                                   <td>Friday, 25th December 2026</td>
                                   <td>12:00 PM</td>
                                   <td>Grand Al-Noor Marquee (JTS)<br><span class="venue-sub">(Near Faridia Park, Tariq Bin Ziad Colony, Sahiwal)</span></td>
                               </tr>
                           </tbody>
                       </table>
                   </div>
               </div>
<div class="section-scroll-hint" onclick="stepSection(1)">
                   <span>Scroll down</span>
                   <span class="scroll-arrow">↓</span>
               </div>
               <div class="gold-section-divider"></div>
               <div class="gold-section-divider"></div>
           </section>

           <!-- SECTION 5: RSVP Page + Footer Quote -->
           <section id="sec-rsvp" class="snap-section">
               <div class="rsvp-box obs fade-up">
                   <div class="rsvp-heading">RSVP:</div>
                   <div class="rsvp-detail">Mr. Ali Ahmer: <a href="tel:03088887023" class="rsvp-phone">0308-8887023</a></div>
                   <div class="rsvp-detail">Mr. Umer Mukhtar: <a href="tel:03009696692" class="rsvp-phone">0300-9696692</a></div>

                   <div class="rsvp-heading" style="margin-top: 28px;">With Best Compliments From:</div>
                   <div class="rsvp-detail">All Relatives &amp; Friends</div>
               </div>

               <div class="footer-text obs fade-up">
                   "Your presence and duas are the only gifts we desire."
               </div>
           </section>
       </div>
    </div>

    <script>
        // ============================================================
        // 0. SHARED FLAGS & CONSTANTS
        // ============================================================
        const isMobile = window.innerWidth <= 768;
        let cW = 0, cH = 0, cDpr = 1;
        let isCurtainOpening = false;
        let isCurtainDone = false;
        let curtainOpenTime = 0;
        let currentPhoto1P = 0; // Section 1: oillamp.png + PNG1.png + Royal Red Curtains & Golden Ribbons
        let currentPhoto2P = 0; // Section 2: couple2.png + couple.png
        let currentPhoto3P = 0; // Section 4: PNG2.png (2.5x larger)

        // ============================================================
        // 1. PER-PIXEL GLOSSY SILK CURTAIN (Opening)
        // ============================================================
        const curtainWrapper = document.getElementById('curtain-wrapper');
        const curtainCanvas = document.getElementById('curtain-canvas');

        function easeInOutCubic(t) {
            return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
        }
        function easeInOutQuart(t) {
            return t < 0.5 ? 8 * t * t * t * t : 1 - Math.pow(-2 * t + 2, 4) / 2;
        }
        function clamp01(val) {
            return Math.max(0, Math.min(1, val));
        }

        function computeSilkPoint(side, u, v, timeSec, rawProgress) {
            const waveAmp = (cW < 600 ? 22 : 42);
            const numFolds = cW < 600 ? 6.8 : 9.8;

            const lag = v * 0.22 + (1 - u) * 0.05;
            const t = clamp01((rawProgress - lag) / 0.73);
            const ease = easeInOutCubic(t);

            const outerX = -0.25 * cW - ease * (0.20 * cW);
            const innerX = (0.504 * cW) * (1.0 - ease * 1.12) - ease * (0.06 * cW);

            const seamPin = u * (1.0 - Math.pow(u, 3.0) * (1.0 - ease));
            const breezePhase = v * 3.8 - timeSec * 1.35 + u * 5.0 + (side === 1 ? 1.15 : 0.0);
            const breeze = Math.sin(breezePhase) * (3.5 + 7.5 * v) * seamPin * (1.0 - ease * 0.35);

            const clothWave = Math.sin(v * Math.PI * 2.4 - rawProgress * 7.5 + u * 2.2)
                            * Math.sin(ease * Math.PI)
                            * waveAmp * u * (0.25 + 0.75 * v);

            const yBase = -0.45 * cH + v * (1.48 * cH);
            const dropY = Math.pow(ease, 1.35) * (cH * 0.28) * (0.15 + 0.85 * u);
            const hemScallop = Math.sin(u * numFolds * Math.PI * 2.0) * 3.5 * v * (1.0 - ease);
            const vertRipple = Math.sin(u * Math.PI * 3.0 + rawProgress * 5.0) * Math.sin(ease * Math.PI) * 10.0 * v;

            const xLocal = outerX + u * (innerX - outerX) + clothWave + breeze;
            const x = side === 0 ? xLocal : (cW - xLocal);
            const y = yBase + dropY + hemScallop + vertRipple;

            return { x, y, ease };
        }

        const gl = curtainCanvas.getContext('webgl', { alpha: true, antialias: true })
                || curtainCanvas.getContext('experimental-webgl', { alpha: true, antialias: true });

        let glState = null;
        if (gl) {
            const vsSource = `
                attribute vec2 a_pos;
                attribute vec2 a_uv;
                attribute vec2 a_meta;
                varying vec2 v_uv;
                varying vec2 v_meta;
                void main() {
                    gl_Position = vec4(a_pos, 0.0, 1.0);
                    v_uv = a_uv;
                    v_meta = a_meta;
                }
            `;
            const fsSource = `
                precision mediump float;
                varying vec2 v_uv;
                varying vec2 v_meta;
                uniform float u_time;
                uniform float u_numFolds;
                uniform float u_alpha;

                void main() {
                    float u = clamp(v_uv.x, 0.0, 1.0);
                    float v = clamp(v_uv.y, 0.0, 1.0);
                    float side = v_meta.x;
                    float ease = v_meta.y;

                    float foldPhase = u * u_numFolds * 6.2831853
                                    + sin(v * 3.6 - u_time * 1.35 + side * 1.15) * 0.48
                                    + ease * 2.6 * u;

                    float slope = cos(foldPhase);
                    float ridge = sin(foldPhase);

                    float vScreen = clamp((v - 0.30) / 0.68, 0.0, 1.0);
                    float stageGlow = 0.84 + 0.22 * exp(-pow((vScreen - 0.34) * 1.9, 2.0));
                    float hemShadow = 1.0 - 0.22 * pow(vScreen, 1.8);
                    float vLight = stageGlow * hemShadow;

                    float sharpSpec = pow(max(0.0, slope), 6.5);
                    float broadSheen = pow(max(0.0, slope), 2.0);
                    float rimSheen = pow(1.0 - abs(slope), 3.0) * 0.20;
                    float valleyShadow = pow(max(0.0, -slope), 1.45);
                    float weave = 0.975 + 0.025 * sin(u * 240.0 + v * 65.0) * sin(v * 300.0);

                    vec3 baseCol;
                    if (stripIdx < 0.5) {
                        baseCol = vec3(0.46, 0.02, 0.07);
                    } else if (stripIdx < 1.5) {
                        baseCol = vec3(0.56, 0.03, 0.09);
                    } else if (stripIdx < 2.5) {
                        baseCol = vec3(0.38, 0.01, 0.05);
                    } else {
                        baseCol = vec3(0.51, 0.02, 0.08);
                    }

                    vec3 shadowCol = vec3(0.30, 0.015, 0.04);
                    vec3 sheenCol  = vec3(0.28, 0.05, 0.09);
                    vec3 specCol   = vec3(0.40, 0.20, 0.23);

                    vec3 silkCol = baseCol
                                 - valleyShadow * shadowCol
                                 + broadSheen * sheenCol
                                 + rimSheen * (sheenCol * 0.9)
                                 + sharpSpec * specCol
                                 + max(0.0, ridge) * 0.04 * sheenCol;

                    vec3 finalCol = silkCol * vLight * weave;
                    gl_FragColor = vec4(clamp(finalCol, 0.0, 1.0), u_alpha);
                }
            `;

            function compileShader(type, src) {
                const s = gl.createShader(type);
                gl.shaderSource(s, src);
                gl.compileShader(s);
                return s;
            }

            const prog = gl.createProgram();
            gl.attachShader(prog, compileShader(gl.VERTEX_SHADER, vsSource));
            gl.attachShader(prog, compileShader(gl.FRAGMENT_SHADER, fsSource));
            gl.linkProgram(prog);
            gl.useProgram(prog);

            const COLS = 48;
            const ROWS = 28;
            const vertsPerSide = (COLS + 1) * (ROWS + 1);
            const totalVerts = vertsPerSide * 2;
            const vertexData = new Float32Array(totalVerts * 6);

            const indices = [];
            for (let s = 0; s < 2; s++) {
                const base = s * vertsPerSide;
                for (let i = 0; i < COLS; i++) {
                    for (let j = 0; j < ROWS; j++) {
                        const v00 = base + i * (ROWS + 1) + j;
                        const v10 = base + (i + 1) * (ROWS + 1) + j;
                        const v01 = v00 + 1;
                        const v11 = v10 + 1;
                        indices.push(v00, v10, v11, v00, v11, v01);
                    }
                }
            }

            const vbo = gl.createBuffer();
            gl.bindBuffer(gl.ARRAY_BUFFER, vbo);
            gl.bufferData(gl.ARRAY_BUFFER, vertexData.byteLength, gl.DYNAMIC_DRAW);

            const ibo = gl.createBuffer();
            gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, ibo);
            gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, new Uint16Array(indices), gl.STATIC_DRAW);

            const aPos = gl.getAttribLocation(prog, 'a_pos');
            const aUv = gl.getAttribLocation(prog, 'a_uv');
            const aMeta = gl.getAttribLocation(prog, 'a_meta');
            gl.enableVertexAttribArray(aPos);
            gl.enableVertexAttribArray(aUv);
            gl.enableVertexAttribArray(aMeta);
            gl.vertexAttribPointer(aPos, 2, gl.FLOAT, false, 24, 0);
            gl.vertexAttribPointer(aUv, 2, gl.FLOAT, false, 24, 8);
            gl.vertexAttribPointer(aMeta, 2, gl.FLOAT, false, 24, 16);

            gl.enable(gl.BLEND);
            gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA);

            glState = {
                COLS, ROWS, vertsPerSide, vertexData,
                indexCount: indices.length,
                uTime: gl.getUniformLocation(prog, 'u_time'),
                uNumFolds: gl.getUniformLocation(prog, 'u_numFolds'),
                uAlpha: gl.getUniformLocation(prog, 'u_alpha')
            };
        }

        const cCtxFallback = !glState ? curtainCanvas.getContext('2d') : null;

        function resizeCurtainCanvas() {
            if (isCurtainDone) return;
            cW = window.innerWidth;
            cH = window.innerHeight;
            cDpr = Math.min(window.devicePixelRatio || 1, 2);
            curtainCanvas.width = Math.floor(cW * cDpr);
            curtainCanvas.height = Math.floor(cH * cDpr);
            if (glState) {
                gl.viewport(0, 0, curtainCanvas.width, curtainCanvas.height);
            } else if (cCtxFallback) {
                cCtxFallback.setTransform(cDpr, 0, 0, cDpr, 0, 0);
            }
        }
        resizeCurtainCanvas();
        window.addEventListener('resize', resizeCurtainCanvas);

        function drawSilkFallback2D(timeSec, rawProgress, alpha) {
            const ctx2 = cCtxFallback;
            ctx2.clearRect(0, 0, cW, cH);
            ctx2.globalAlpha = alpha;
            const ROWS = 48;
            const numFolds = cW < 600 ? 6.8 : 9.8;

            for (let side = 0; side < 2; side++) {
                for (let j = 0; j < ROWS; j++) {
                    const v0 = j / ROWS;
                    const v1 = (j + 1) / ROWS;
                    const vMid = (v0 + v1) * 0.5;
                    const pStart = computeSilkPoint(side, 0, vMid, timeSec, rawProgress);
                    const pEnd = computeSilkPoint(side, 1, vMid, timeSec, rawProgress);
                    const p00 = computeSilkPoint(side, 0, v0, timeSec, rawProgress);
                    const p10 = computeSilkPoint(side, 1, v0, timeSec, rawProgress);
                    const p11 = computeSilkPoint(side, 1, v1, timeSec, rawProgress);
                    const p01 = computeSilkPoint(side, 0, v1, timeSec, rawProgress);

                    const grad = ctx2.createLinearGradient(pStart.x, pStart.y, pEnd.x, pEnd.y);
                    const stops = 36;
                    for (let s = 0; s <= stops; s++) {
                        const u = s / stops;
                        const phase = u * numFolds * Math.PI * 2 + Math.sin(vMid * 3.6 - timeSec * 1.35) * 0.45;
                        const cosVal = Math.cos(phase);
                        const spec = cosVal > 0 ? Math.pow(cosVal, 4.0) : 0;
                        const shad = cosVal < 0 ? Math.pow(-cosVal, 1.3) : 0;
                        grad.addColorStop(u, `rgb(${Math.round(130+spec*115-shad*90)},${Math.round(8+spec*65-shad*8)},${Math.round(22+spec*70-shad*16)})`);
                    }
                    ctx2.fillStyle = grad;
                    ctx2.beginPath();
                    ctx2.moveTo(p00.x, p00.y - 0.8);
                    ctx2.lineTo(p10.x, p10.y - 0.8);
                    ctx2.lineTo(p11.x, p11.y + 0.8);
                    ctx2.lineTo(p01.x, p01.y + 0.8);
                    ctx2.closePath();
                    ctx2.fill();
                }
            }
            ctx2.globalAlpha = 1;
        }

        function renderCurtainFrame(now) {
            if (isCurtainDone) return;
            const timeSec = now / 1000;
            let rawProgress = 0;

            if (isCurtainOpening) {
                const elapsed = (now - curtainOpenTime) / 1000;
                rawProgress = clamp01(elapsed / 2.6);
            }

            const alpha = rawProgress > 0.82 ? Math.max(0, 1 - (rawProgress - 0.82) / 0.18) : 1.0;

            if (glState) {
                const { COLS, ROWS, vertexData, indexCount, uTime, uNumFolds, uAlpha } = glState;
                let idx = 0;
                for (let side = 0; side < 2; side++) {
                    for (let i = 0; i <= COLS; i++) {
                        const u = i / COLS;
                        for (let j = 0; j <= ROWS; j++) {
                            const v = j / ROWS;
                            const pt = computeSilkPoint(side, u, v, timeSec, rawProgress);
                            vertexData[idx++] = (pt.x / cW) * 2.0 - 1.0;
                            vertexData[idx++] = 1.0 - (pt.y / cH) * 2.0;
                            vertexData[idx++] = u;
                            vertexData[idx++] = v;
                            vertexData[idx++] = side;
                            vertexData[idx++] = pt.ease;
                        }
                    }
                }
                gl.clearColor(0, 0, 0, 0);
                gl.clear(gl.COLOR_BUFFER_BIT);
                gl.uniform1f(uTime, timeSec);
                gl.uniform1f(uNumFolds, cW < 600 ? 6.8 : 9.8);
                gl.uniform1f(uAlpha, alpha);
                gl.bufferSubData(gl.ARRAY_BUFFER, 0, vertexData);
                gl.drawElements(gl.TRIANGLES, indexCount, gl.UNSIGNED_SHORT, 0);
            } else if (cCtxFallback) {
                drawSilkFallback2D(timeSec, rawProgress, alpha);
            }

            if (rawProgress >= 1) {
                isCurtainDone = true;
                curtainWrapper.style.display = 'none';
                return;
            }
            requestAnimationFrame(renderCurtainFrame);
        }

        requestAnimationFrame(renderCurtainFrame);

        // ============================================================
        // 2. AUTO-FIT BISMILLAH + PRE-BAKED THIN GOLD BORDER & DROP SHADOW
        // ============================================================
        function fitBismillah() {
            const el = document.querySelector('.bismillah');
            if (!el) return;
            el.style.fontSize = '';
            const maxWidth = window.innerWidth - 56;
            const naturalWidth = el.scrollWidth;
            if (naturalWidth > maxWidth && naturalWidth > 0) {
                const currentFontSize = parseFloat(window.getComputedStyle(el).fontSize);
                const scaledSize = currentFontSize * (maxWidth / naturalWidth) * 0.94;
                el.style.fontSize = scaledSize + 'px';
            }
        }
        window.addEventListener('load', fitBismillah);
        window.addEventListener('resize', fitBismillah);
        if (document.fonts && document.fonts.ready) {
            document.fonts.ready.then(fitBismillah);
        }

        function applyGoldBorderToImage(imgId, allowEdgeToEdgeCover) {
            const img = document.getElementById(imgId);
            if (!img || img.dataset.goldBorderApplied) return;

            function process() {
                if (img.dataset.goldBorderApplied) return;
                const origW = img.naturalWidth;
                const origH = img.naturalHeight;
                if (!origW || !origH) return;

                if (allowEdgeToEdgeCover) {
                    const testCanvas = document.createElement('canvas');
                    testCanvas.width = 4; testCanvas.height = 4;
                    const tCtx = testCanvas.getContext('2d');
                    tCtx.drawImage(img, 0, 0, 4, 4);
                    const px = tCtx.getImageData(0, 0, 1, 1).data;
                    if (px[3] > 235) {
                        img.dataset.goldBorderApplied = '1';
                        return;
                    }
                }

                const maxCanvasW = 720;
                const downScale = origW > maxCanvasW ? (maxCanvasW / origW) : 1;
                const w = Math.round(origW * downScale);
                const h = Math.round(origH * downScale);

                const pad = 26;
                const cw = w + pad * 2;
                const ch = h + pad * 2;

                const goldSil = document.createElement('canvas');
                goldSil.width = cw;
                goldSil.height = ch;
                const gsCtx = goldSil.getContext('2d');
                gsCtx.drawImage(img, pad, pad, w, h);
                gsCtx.globalCompositeOperation = 'source-in';

                const grad = gsCtx.createLinearGradient(0, 0, cw, ch);
                grad.addColorStop(0.0, '#fff9d6');
                grad.addColorStop(0.28, '#e6be4c');
                grad.addColorStop(0.55, '#fff0b3');
                grad.addColorStop(0.80, '#a8791a');
                grad.addColorStop(1.0, '#ffe680');
                gsCtx.fillStyle = grad;
                gsCtx.fillRect(0, 0, cw, ch);

                const out = document.createElement('canvas');
                out.width = cw;
                out.height = ch;
                const oCtx = out.getContext('2d');

                const borderPx = Math.max(1.6, (w / 360) * 1.65);
                const steps = 28;

                oCtx.save();
                oCtx.shadowColor = 'rgba(0, 0, 0, 0.52)';
                oCtx.shadowBlur = Math.max(8, (w / 360) * 14);
                oCtx.shadowOffsetX = -Math.round((w / 360) * 5);
                oCtx.shadowOffsetY = Math.round((w / 360) * 10);
                oCtx.drawImage(img, pad, pad, w, h);
                oCtx.restore();

                oCtx.save();
                oCtx.shadowColor = 'rgba(255, 240, 178, 0.45)';
                oCtx.shadowBlur = Math.max(3, (w / 360) * 4);
                for (let i = 0; i < steps; i++) {
                    const ang = (i * Math.PI * 2) / steps;
                    oCtx.drawImage(goldSil, Math.cos(ang) * borderPx, Math.sin(ang) * borderPx);
                }
                oCtx.restore();

                for (let i = 0; i < steps; i++) {
                    const ang = (i * Math.PI * 2) / steps;
                    oCtx.drawImage(goldSil, Math.cos(ang) * (borderPx * 0.65), Math.sin(ang) * (borderPx * 0.65));
                }

                oCtx.drawImage(img, pad, pad, w, h);

                img.dataset.goldBorderApplied = '1';
                img.src = out.toDataURL('image/png');
            }

            if (img.complete && img.naturalWidth > 0) {
                process();
            } else {
                img.addEventListener('load', process, { once: true });
            }
        }
        applyGoldBorderToImage('oillamp-img', true);
        applyGoldBorderToImage('png1-img', false);
        applyGoldBorderToImage('couple2-img', false);
        applyGoldBorderToImage('couple-img', false);
        applyGoldBorderToImage('png2-img', false);

        // ============================================================
        // 3. ROYAL RED CURTAINS + GOLDEN SPARKLING RIBBONS & BEADS
        //    (Limited to 50% of Mobile Screen, Draped Behind Text!)
        // ============================================================
        const baraatSecEl = document.getElementById('sec-baraat-invite');
        const baraatCurtainCanvas = document.getElementById('baraat-curtains-canvas');
        const baraatRibbonsCanvas = document.getElementById('baraat-ribbons-canvas');
        const rbCtx = baraatRibbonsCanvas.getContext('2d');
        let mcW = 0, mcH = 0, mcDpr = 1;

        const mGl = baraatCurtainCanvas.getContext('webgl', { alpha: true, antialias: true })
                 || baraatCurtainCanvas.getContext('experimental-webgl', { alpha: true, antialias: true });

        let mGlState = null;
        if (mGl) {
            const mVs = `
                attribute vec2 a_pos;
                attribute vec2 a_uv;
                attribute vec2 a_meta;
                varying vec2 v_uv;
                varying vec2 v_meta;
                void main() {
                    gl_Position = vec4(a_pos, 0.0, 1.0);
                    v_uv = a_uv;
                    v_meta = a_meta;
                }
            `;
            const mFs = `
                precision mediump float;
                varying vec2 v_uv;
                varying vec2 v_meta;
                uniform float u_time;
                uniform float u_alpha;

                void main() {
                    float u = clamp(v_uv.x, 0.0, 1.0);
                    float v = clamp(v_uv.y, 0.0, 1.0);
                    float stripIdx = v_meta.x;
                    float ease = v_meta.y;

                    float foldPhase = u * 2.5 * 6.2831853
                                    + sin(v * 3.4 - u_time * 1.35 + stripIdx * 1.1) * 0.45
                                    + ease * 1.6 * u;

                    float slope = cos(foldPhase);
                    float ridge = sin(foldPhase);

                    float stageGlow = 0.85 + 0.20 * exp(-pow((v - 0.36) * 1.8, 2.0));
                    float hemShadow = 1.0 - 0.22 * pow(v, 1.8);
                    float vLight = stageGlow * hemShadow;

                    float sharpSpec = pow(max(0.0, slope), 6.5);
                    float broadSheen = pow(max(0.0, slope), 2.0);
                    float rimSheen = pow(1.0 - abs(slope), 3.0) * 0.20;
                    float valleyShadow = pow(max(0.0, -slope), 1.45);
                    float weave = 0.975 + 0.025 * sin(u * 240.0 + v * 65.0) * sin(v * 300.0);

                    // 4 layered Royal Red silk strips with rich crimson & burgundy depth
                    vec3 baseCol;
                    if (stripIdx < 0.5) {
                        baseCol = vec3(0.46, 0.02, 0.07);
                    } else if (stripIdx < 1.5) {
                        baseCol = vec3(0.56, 0.03, 0.09);
                    } else if (stripIdx < 2.5) {
                        baseCol = vec3(0.38, 0.01, 0.05);
                    } else {
                        baseCol = vec3(0.51, 0.02, 0.08);
                    }

                    vec3 shadowCol = vec3(0.30, 0.015, 0.04);
                    vec3 sheenCol  = vec3(0.28, 0.05, 0.09);
                    vec3 specCol   = vec3(0.40, 0.20, 0.23);

                    vec3 silkCol = baseCol
                                 - valleyShadow * shadowCol
                                 + broadSheen * sheenCol
                                 + rimSheen * (sheenCol * 0.9)
                                 + sharpSpec * specCol
                                 + max(0.0, ridge) * 0.04 * sheenCol;

                    vec3 finalCol = silkCol * vLight * weave;
                    gl_FragColor = vec4(clamp(finalCol, 0.0, 1.0), u_alpha);
                }
            `;

            function mCompile(type, src) {
                const s = mGl.createShader(type);
                mGl.shaderSource(s, src);
                mGl.compileShader(s);
                return s;
            }

            const mProg = mGl.createProgram();
            mGl.attachShader(mProg, mCompile(mGl.VERTEX_SHADER, mVs));
            mGl.attachShader(mProg, mCompile(mGl.FRAGMENT_SHADER, mFs));
            mGl.linkProgram(mProg);
            mGl.useProgram(mProg);

            const M_COLS = 12;
            const M_ROWS = 22;
            const mVertsPerStrip = (M_COLS + 1) * (M_ROWS + 1);
            const mTotalVerts = mVertsPerStrip * 4;
            const mVertexData = new Float32Array(mTotalVerts * 6);

            const mIndices = [];
            for (let k = 0; k < 4; k++) {
                const base = k * mVertsPerStrip;
                for (let i = 0; i < M_COLS; i++) {
                    for (let j = 0; j < M_ROWS; j++) {
                        const v00 = base + i * (M_ROWS + 1) + j;
                        const v10 = base + (i + 1) * (M_ROWS + 1) + j;
                        const v01 = v00 + 1;
                        const v11 = v10 + 1;
                        mIndices.push(v00, v10, v11, v00, v11, v01);
                    }
                }
            }

            const mVbo = mGl.createBuffer();
            mGl.bindBuffer(mGl.ARRAY_BUFFER, mVbo);
            mGl.bufferData(mGl.ARRAY_BUFFER, mVertexData.byteLength, mGl.DYNAMIC_DRAW);

            const mIbo = mGl.createBuffer();
            mGl.bindBuffer(mGl.ELEMENT_ARRAY_BUFFER, mIbo);
            mGl.bufferData(mGl.ELEMENT_ARRAY_BUFFER, new Uint16Array(mIndices), gl.STATIC_DRAW);

            const maPos = mGl.getAttribLocation(mProg, 'a_pos');
            const maUv = mGl.getAttribLocation(mProg, 'a_uv');
            const maMeta = mGl.getAttribLocation(mProg, 'a_meta');
            mGl.enableVertexAttribArray(maPos);
            mGl.enableVertexAttribArray(maUv);
            mGl.enableVertexAttribArray(maMeta);
            mGl.vertexAttribPointer(maPos, 2, mGl.FLOAT, false, 24, 0);
            mGl.vertexAttribPointer(maUv, 2, mGl.FLOAT, false, 24, 8);
            mGl.vertexAttribPointer(maMeta, 2, mGl.FLOAT, false, 24, 16);

            mGl.enable(mGl.BLEND);
            mGl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA);

            mGlState = {
                M_COLS, M_ROWS, mVertexData,
                indexCount: mIndices.length,
                uTime: mGl.getUniformLocation(mProg, 'u_time'),
                uAlpha: mGl.getUniformLocation(mProg, 'u_alpha')
            };
        }

        const mCtx2D = !mGlState ? baraatCurtainCanvas.getContext('2d') : null;
        const ROYAL_RED_2D_PAL = [
            { s: [68, 2, 10], m: [118, 6, 18], h: [168, 22, 38], p: [222, 82, 98] },
            { s: [82, 4, 12], m: [142, 8, 24], h: [192, 30, 48], p: [238, 98, 114] },
            { s: [56, 1, 8],  m: [98, 4, 14],  h: [146, 18, 32], p: [204, 68, 84] },
            { s: [74, 3, 11], m: [130, 7, 21], h: [180, 26, 44], p: [228, 90, 106] }
        ];

        function resizeBaraatCurtainCanvas() {
            if (!baraatSecEl) return;
            mcW = baraatSecEl.clientWidth || window.innerWidth;
            mcH = baraatSecEl.clientHeight || window.innerHeight;
            mcDpr = isMobile ? Math.min(window.devicePixelRatio || 1, 1.25) : Math.min(window.devicePixelRatio || 1, 2);

            baraatCurtainCanvas.width = Math.floor(mcW * mcDpr);
            baraatCurtainCanvas.height = Math.floor(mcH * mcDpr);
            baraatRibbonsCanvas.width = Math.floor(mcW * mcDpr);
            baraatRibbonsCanvas.height = Math.floor(mcH * mcDpr);

            if (mGlState) {
                mGl.viewport(0, 0, baraatCurtainCanvas.width, baraatCurtainCanvas.height);
            } else if (mCtx2D) {
                mCtx2D.setTransform(mcDpr, 0, 0, mcDpr, 0, 0);
            }
            rbCtx.setTransform(mcDpr, 0, 0, mcDpr, 0, 0);
        }
        resizeBaraatCurtainCanvas();

        function drawSparkleStar(ctx, x, y, r, alpha) {
            if (alpha <= 0.03) return;
            ctx.save();
            ctx.globalAlpha = alpha;
            ctx.translate(x, y);
            ctx.fillStyle = '#fff9d6';
            ctx.beginPath();
            ctx.moveTo(0, -r);
            ctx.quadraticCurveTo(0, 0, r, 0);
            ctx.quadraticCurveTo(0, 0, 0, r);
            ctx.quadraticCurveTo(0, 0, -r, 0);
            ctx.quadraticCurveTo(0, 0, 0, -r);
            ctx.fill();
            ctx.restore();
        }

        function drawGoldenBead(ctx, x, y, r) {
            ctx.save();
            const g = ctx.createRadialGradient(x - r * 0.3, y - r * 0.3, r * 0.1, x, y, r);
            g.addColorStop(0.0, '#ffffff');
            g.addColorStop(0.35, '#ffe885');
            g.addColorStop(0.75, '#d4af37');
            g.addColorStop(1.0, '#8a620a');
            ctx.fillStyle = g;
            ctx.beginPath();
            ctx.arc(x, y, r, 0, Math.PI * 2);
            ctx.fill();
            ctx.restore();
        }

        function renderBaraatCurtains(timeSec, dropProgress) {
            rbCtx.clearRect(0, 0, mcW, mcH);

            if (dropProgress <= 0.004) {
                if (mGlState) {
                    mGl.clearColor(0, 0, 0, 0);
                    mGl.clear(mGl.COLOR_BUFFER_BIT);
                } else if (mCtx2D) {
                    mCtx2D.clearRect(0, 0, mcW, mcH);
                }
                return;
            }

            // Limit Royal Red curtains strictly to <= 50% of mobile screen, 28% on desktop
            const totalBandW = mcW <= 768 ? mcW * 0.465 : mcW * 0.28;
            const stripW = (totalBandW / 4) * 1.15;

            function getStripPt(k, u, v, localP, ease, baseX, fullH, curDropY) {
                const breeze = Math.sin(v * 3.6 - timeSec * 1.35 + k * 1.1 + u * 2.5) * (2.5 + 6.5 * v);
                const dropWave = Math.sin(v * Math.PI * 2.0 - localP * 6.0) * Math.sin(ease * Math.PI) * 12.0 * v;
                const gather = 1.0 - (1.0 - ease) * 0.16 * v;
                let x = baseX + u * stripW * gather + breeze + dropWave;
                if (mcW <= 768) x = Math.min(x, mcW * 0.50);
                const y = curDropY + v * fullH + Math.sin(u * 2.5 * Math.PI * 2.0) * 3.0 * v;
                return { x, y };
            }

            if (mGlState) {
                const { M_COLS, M_ROWS, mVertexData, indexCount, uTime, uAlpha } = mGlState;
                let idx = 0;

                for (let k = 0; k < 4; k++) {
                    const localP = clamp01((dropProgress - k * 0.075) / 0.775);
                    const ease = easeInOutCubic(localP);
                    const baseX = k * (totalBandW / 4) - 4;
                    const fullH = mcH * (0.94 - k * 0.055);
                    const curDropY = -fullH * (1.0 - ease);

                    for (let i = 0; i <= M_COLS; i++) {
                        const u = i / M_COLS;
                        for (let j = 0; j <= M_ROWS; j++) {
                            const v = j / M_ROWS;
                            const pt = getStripPt(k, u, v, localP, ease, baseX, fullH, curDropY);
                            mVertexData[idx++] = (pt.x / mcW) * 2.0 - 1.0;
                            mVertexData[idx++] = 1.0 - (pt.y / mcH) * 2.0;
                            mVertexData[idx++] = u;
                            mVertexData[idx++] = v;
                            mVertexData[idx++] = k;
                            mVertexData[idx++] = ease;
                        }
                    }
                }

                mGl.clearColor(0, 0, 0, 0);
                mGl.clear(mGl.COLOR_BUFFER_BIT);
                mGl.uniform1f(uTime, timeSec);
                mGl.uniform1f(uAlpha, Math.min(0.95, dropProgress * 1.3));
                mGl.bufferSubData(mGl.ARRAY_BUFFER, 0, mVertexData);
                mGl.drawElements(mGl.TRIANGLES, indexCount, mGl.UNSIGNED_SHORT, 0);
            } else if (mCtx2D) {
                mCtx2D.clearRect(0, 0, mcW, mcH);
                const ROWS = 18;
                for (let k = 0; k < 4; k++) {
                    const localP = clamp01((dropProgress - k * 0.075) / 0.775);
                    const ease = easeInOutCubic(localP);
                    if (ease <= 0.005) continue;
                    const baseX = k * (totalBandW / 4) - 4;
                    const fullH = mcH * (0.94 - k * 0.055);
                    const curDropY = -fullH * (1.0 - ease);
                    const pal = ROYAL_RED_2D_PAL[k];
                    mCtx2D.save();
                    mCtx2D.globalAlpha = Math.min(0.95, ease * 1.25);
                    for (let j = 0; j < ROWS; j++) {
                        const v0 = j / ROWS, v1 = (j + 1) / ROWS;
                        const p0L = getStripPt(k, 0, v0, localP, ease, baseX, fullH, curDropY);
                        const p0R = getStripPt(k, 1, v0, localP, ease, baseX, fullH, curDropY);
                        const p1L = getStripPt(k, 0, v1, localP, ease, baseX, fullH, curDropY);
                        const p1R = getStripPt(k, 1, v1, localP, ease, baseX, fullH, curDropY);
                        if (p1L.y < -4 || p0L.y > mcH + 4) continue;
                        const grad = mCtx2D.createLinearGradient(p0L.x, p0L.y, p0R.x, p0R.y);
                        grad.addColorStop(0.0, `rgb(${pal.s[0]},${pal.s[1]},${pal.s[2]})`);
                        grad.addColorStop(0.25, `rgb(${pal.m[0]},${pal.m[1]},${pal.m[2]})`);
                        grad.addColorStop(0.45, `rgb(${pal.h[0]},${pal.h[1]},${pal.h[2]})`);
                        grad.addColorStop(0.55, `rgb(${pal.p[0]},${pal.p[1]},${pal.p[2]})`);
                        grad.addColorStop(0.75, `rgb(${pal.m[0]},${pal.m[1]},${pal.m[2]})`);
                        grad.addColorStop(1.0, `rgb(${pal.s[0]},${pal.s[1]},${pal.s[2]})`);
                        mCtx2D.fillStyle = grad;
                        mCtx2D.beginPath();
                        mCtx2D.moveTo(p0L.x, p0L.y - 0.7);
                        mCtx2D.lineTo(p0R.x, p0R.y - 0.7);
                        mCtx2D.lineTo(p1R.x, p1R.y + 0.7);
                        mCtx2D.lineTo(p1L.x, p1L.y + 0.7);
                        mCtx2D.closePath();
                        mCtx2D.fill();
                    }
                    mCtx2D.restore();
                }
            }

            // --- Draw Golden Sparkling Ribbons & Hanging Beads Synced to Each Curtain Strip ---
            for (let k = 0; k < 4; k++) {
                const localP = clamp01((dropProgress - k * 0.075) / 0.775);
                const ease = easeInOutCubic(localP);
                if (ease <= 0.05) continue;

                const baseX = k * (totalBandW / 4) - 4;
                const fullH = mcH * (0.94 - k * 0.055);
                const curDropY = -fullH * (1.0 - ease);
                const stripAlpha = Math.min(0.95, ease * 1.25);

                rbCtx.save();
                rbCtx.globalAlpha = stripAlpha;

                // 1. Vertical shimmering golden ribbon edge along the right edge of each silk strip
                const ribGrad = rbCtx.createLinearGradient(0, Math.max(0, curDropY), 0, curDropY + fullH);
                ribGrad.addColorStop(0.0, '#b8860b');
                ribGrad.addColorStop(0.3, '#fff3b0');
                ribGrad.addColorStop(0.55, '#ffd700');
                ribGrad.addColorStop(0.8, '#fff4b8');
                ribGrad.addColorStop(1.0, '#aa7c11');

                rbCtx.strokeStyle = ribGrad;
                rbCtx.lineWidth = mcW <= 768 ? 2.4 : 3.2;
                rbCtx.lineCap = 'round';
                rbCtx.beginPath();
                const steps = 16;
                for (let j = 0; j <= steps; j++) {
                    const v = j / steps;
                    const pt = getStripPt(k, 0.94, v, localP, ease, baseX, fullH, curDropY);
                    if (j === 0) rbCtx.moveTo(pt.x, pt.y);
                    else rbCtx.lineTo(pt.x, pt.y);
                }
                rbCtx.stroke();

                // 2. Decorative Golden Ribbon Swag Band across upper-middle of each strip (v = 0.25)
                const swagL = getStripPt(k, 0.06, 0.24, localP, ease, baseX, fullH, curDropY);
                const swagM = getStripPt(k, 0.50, 0.29, localP, ease, baseX, fullH, curDropY);
                const swagR = getStripPt(k, 0.94, 0.24, localP, ease, baseX, fullH, curDropY);
                if (swagM.y > -20 && swagM.y < mcH) {
                    rbCtx.strokeStyle = '#ffe885';
                    rbCtx.lineWidth = mcW <= 768 ? 2.2 : 2.8;
                    rbCtx.beginPath();
                    rbCtx.moveTo(swagL.x, swagL.y);
                    rbCtx.quadraticCurveTo(swagM.x, swagM.y, swagR.x, swagR.y);
                    rbCtx.stroke();

                    const tailWave1 = Math.sin(timeSec * 2.2 + k) * 5;
                    const tailWave2 = Math.cos(timeSec * 2.0 + k) * 5;
                    rbCtx.lineWidth = 2.0;
                    rbCtx.beginPath();
                    rbCtx.moveTo(swagM.x, swagM.y - 2);
                    rbCtx.quadraticCurveTo(swagM.x - 6 + tailWave1, swagM.y + 18, swagM.x - 10 + tailWave1, swagM.y + 38);
                    rbCtx.moveTo(swagM.x, swagM.y - 2);
                    rbCtx.quadraticCurveTo(swagM.x + 6 + tailWave2, swagM.y + 20, swagM.x + 11 + tailWave2, swagM.y + 42);
                    rbCtx.stroke();

                    drawGoldenBead(rbCtx, swagM.x, swagM.y - 2, mcW <= 768 ? 3.5 : 4.5);
                }

                // 3. Hanging Golden Bead Tassels along the bottom hem
                const beadStrands = [0.22, 0.50, 0.78];
                for (let sIdx = 0; sIdx < beadStrands.length; sIdx++) {
                    const uPos = beadStrands[sIdx];
                    const hemPt = getStripPt(k, uPos, 1.0, localP, ease, baseX, fullH, curDropY);
                    if (hemPt.y < -30 || hemPt.y > mcH + 10) continue;

                    const strandLen = (sIdx === 1 ? 30 : 22) * (mcW <= 768 ? 0.85 : 1.0);
                    const sway = Math.sin(timeSec * 2.4 + k * 1.5 + sIdx) * 4;

                    rbCtx.strokeStyle = 'rgba(255, 224, 120, 0.85)';
                    rbCtx.lineWidth = 1.1;
                    rbCtx.beginPath();
                    rbCtx.moveTo(hemPt.x, hemPt.y);
                    rbCtx.quadraticCurveTo(hemPt.x + sway * 0.5, hemPt.y + strandLen * 0.5, hemPt.x + sway, hemPt.y + strandLen);
                    rbCtx.stroke();

                    const beadCount = sIdx === 1 ? 4 : 3;
                    for (let b = 1; b <= beadCount; b++) {
                        const bt = b / beadCount;
                        const bx = hemPt.x + sway * bt;
                        const by = hemPt.y + strandLen * bt;
                        const br = (b === beadCount ? 3.4 : 2.3) * (mcW <= 768 ? 0.85 : 1.0);
                        drawGoldenBead(rbCtx, bx, by, br);
                    }
                }

                // 4. Twinkling Golden Sparkles
                for (let sp = 0; sp < 4; sp++) {
                    const sv = 0.18 + sp * 0.24;
                    const su = sp % 2 === 0 ? 0.94 : 0.50;
                    const spPt = getStripPt(k, su, sv, localP, ease, baseX, fullH, curDropY);
                    if (spPt.y > 0 && spPt.y < mcH) {
                        const twinkle = Math.pow(Math.max(0, Math.sin(timeSec * 3.8 + k * 2.1 + sp * 1.7)), 4);
                        drawSparkleStar(rbCtx, spPt.x, spPt.y, (mcW <= 768 ? 5.5 : 7.5), twinkle * stripAlpha);
                    }
                }

                rbCtx.restore();
            }
        }

        // ============================================================
        // 4. 60FPS SIDE-FRAMED PARALLAX DECOR
        // ============================================================
        const secondaryBackdrop = document.getElementById('secondary-theme-backdrop');
        const bgDecorCanvas = document.getElementById('bg-decor-canvas');
        const fgDecorCanvas = document.getElementById('fg-decor-canvas');
        const bgCtx = bgDecorCanvas.getContext('2d');
        const fgCtx = fgDecorCanvas.getContext('2d');

        const shapeTypes = ['heart', 'flower', 'butterfly', 'sparkle'];
        const weddingColors = ['#ffd700', '#fff8e7', '#ffb6c1', '#ff8fa3', '#f5c26b', '#ffffff', '#ffe599'];

        function drawVectorShape(ctx, type, color) {
            ctx.save();
            ctx.fillStyle = color;

            if (type === 'heart') {
                const p = new Path2D("M16 28.5C16 28.5 4 20 4 10C4 5.6 7.6 2 12 2C14.4 2 16 3.6 16 3.6C16 3.6 17.6 2 20 2C24.4 2 28 5.6 28 10C28 20 16 28.5 16 28.5Z");
                ctx.fill(p);
            } else if (type === 'sparkle') {
                const p = new Path2D("M16 2 Q16 16 2 16 Q16 16 16 30 Q16 16 30 16 Q16 16 16 2 Z");
                ctx.fill(p);
            } else if (type === 'butterfly') {
                const leftW = new Path2D("M 15 16 C 5 4 0 10 7 16 C 0 22 5 28 15 16 Z");
                const rightW = new Path2D("M 17 16 C 27 4 32 10 25 16 C 32 22 27 28 17 16 Z");
                ctx.fill(leftW);
                ctx.fill(rightW);
                ctx.fillStyle = '#4a1218';
                ctx.beginPath();
                ctx.roundRect ? ctx.roundRect(15, 8, 2, 16, 1) : ctx.rect(15, 8, 2, 16);
                ctx.fill();
            } else if (type === 'flower') {
                const petal = new Path2D("M 16 16 C 4 10 6 -2 16 2 C 26 -2 28 10 16 16 Z");
                const innerPetal = new Path2D("M 16 16 C 6 12 8 2 16 5 C 24 2 26 12 16 16 Z");

                ctx.strokeStyle = 'rgba(255,255,255,0.85)';
                ctx.lineWidth = 0.5;
                for (let k = 0; k < 5; k++) {
                    ctx.save();
                    ctx.translate(16, 16);
                    ctx.rotate((k * 72 * Math.PI) / 180);
                    ctx.translate(-16, -16);
                    ctx.fill(petal);
                    ctx.stroke(petal);
                    ctx.restore();
                }

                ctx.fillStyle = 'rgba(255,255,255,0.42)';
                for (let k = 0; k < 5; k++) {
                    ctx.save();
                    ctx.translate(16, 16);
                    ctx.rotate(((k * 72 + 36) * Math.PI) / 180);
                    ctx.translate(-16, -16);
                    ctx.fill(innerPetal);
                    ctx.restore();
                }

                ctx.fillStyle = '#ffd700';
                ctx.beginPath();
                ctx.arc(16, 16, 3, 0, Math.PI * 2);
                ctx.fill();

                ctx.fillStyle = 'rgba(255,255,255,0.85)';
                ctx.beginPath();
                ctx.arc(16, 16, 1.4, 0, Math.PI * 2);
                ctx.fill();
            }
            ctx.restore();
        }

        const spriteCache = {};
        function getBlurredSprite(type, color, blurPx) {
            const key = `${type}|${color}|${blurPx}`;
            if (spriteCache[key]) return spriteCache[key];

            const size = 112;
            const raw = document.createElement('canvas');
            raw.width = size;
            raw.height = size;
            const rCtx = raw.getContext('2d');
            rCtx.translate(24, 24);
            rCtx.scale(2, 2);
            drawVectorShape(rCtx, type, color);

            if (blurPx <= 0.1) {
                spriteCache[key] = raw;
                return raw;
            }

            const out = document.createElement('canvas');
            out.width = size;
            out.height = size;
            const oCtx = out.getContext('2d');

            if ('filter' in oCtx) {
                oCtx.filter = `blur(${blurPx}px)`;
                oCtx.drawImage(raw, 0, 0);
            } else {
                oCtx.globalAlpha = 0.14;
                const r = blurPx * 1.1;
                for (let a = 0; a < 8; a++) {
                    const ang = (a * Math.PI) / 4;
                    oCtx.drawImage(raw, Math.cos(ang) * r, Math.sin(ang) * r);
                }
                oCtx.globalAlpha = 0.35;
                oCtx.drawImage(raw, 0, 0);
            }

            spriteCache[key] = out;
            return out;
        }

        const bgCount = isMobile ? 24 : 56;
        const fgCount = isMobile ? 10 : 24;

        let dW = 0, dH = 0, dDpr = 1;
        function resizeDecorCanvases() {
            dW = window.innerWidth;
            dH = window.innerHeight;
            dDpr = isMobile ? Math.min(window.devicePixelRatio || 1, 1.25) : Math.min(window.devicePixelRatio || 1, 2);

            [bgDecorCanvas, fgDecorCanvas].forEach(c => {
                c.width = Math.floor(dW * dDpr);
                c.height = Math.floor(dH * dDpr);
            });
            bgCtx.setTransform(dDpr, 0, 0, dDpr, 0, 0);
            fgCtx.setTransform(dDpr, 0, 0, dDpr, 0, 0);
        }
        resizeDecorCanvases();

        function makeParticle(isFg) {
            const type = shapeTypes[Math.floor(Math.random() * shapeTypes.length)];
            const color = weddingColors[Math.floor(Math.random() * weddingColors.length)];
            const sizePx = isFg ? (Math.random() * 26 + 32) : (Math.random() * 20 + 16);
            const blurPx = isFg ? 3.0 : 1.5;

            const isLeft = Math.random() > 0.5;
            const marginBand = isMobile ? 0.08 : 0.14;
            const xFrac = isLeft
                ? (0.02 + Math.random() * marginBand)
                : (0.98 - Math.random() * marginBand);

            return {
                type,
                sprite: getBlurredSprite(type, color, blurPx),
                xFrac,
                yFrac: Math.random(),
                sizePx,
                alpha: isFg ? 0.65 : 0.55,
                phase: Math.random() * Math.PI * 2,
                floatSpeed: isFg ? 0.78 : 1.05,
                floatAmp: isFg ? 18 : 14,
                swayAmp: isFg ? 6 : 4,
                flapPhase: Math.random() * Math.PI * 2,
                popStart: 0,
                lastX: -999,
                lastY: -999
            };
        }

        const bgParticles = [];
        for (let i = 0; i < bgCount; i++) bgParticles.push(makeParticle(false));

        const fgParticles = [];
        for (let i = 0; i < fgCount; i++) fgParticles.push(makeParticle(true));

        const numFlocks = isMobile ? 3 : 5;
        const birdFlocks = [];
        for (let f = 0; f < numFlocks; f++) {
            const isRight = Math.random() > 0.5;
            const duration = Math.random() * 25 + 30;
            const yBaseFrac = Math.random() * 0.65 + 0.12;
            const birdsInFlock = Math.floor(Math.random() * 3) + 3;
            const birds = [];
            for (let b = 0; b < birdsInFlock; b++) {
                const xOff = isRight ? -(b * 35 + Math.random() * 10) : (b * 35 + Math.random() * 10);
                const yOff = (b % 2 === 0 ? 1 : -1) * (Math.ceil(b / 2) * 20) + (Math.random() * 10 - 5);
                birds.push({
                    xOff,
                    yOff,
                    scale: (Math.random() * 15 + 30) / 52,
                    flapPhase: Math.random() * Math.PI * 2,
                    popStart: 0,
                    lastX: -999,
                    lastY: -999
                });
            }
            birdFlocks.push({
                isRight,
                duration,
                timeOffset: Math.random() * duration,
                yBaseFrac,
                birds
            });
        }

        // ============================================================
        // 5. LOCKED SINGLE-SCROLL + DYNAMIC ROTATING IMAGES & CURTAINS
        // ============================================================
        const mainContent = document.getElementById('main-content');
        const part2Section = document.getElementById('part2-section');
        const oillampWrap = document.getElementById('oillamp-wrap');
        const png1Wrap = document.getElementById('png1-wrap');
        const couple2Wrap = document.getElementById('couple-photo-wrap-2');
        const coupleWrap = document.getElementById('couple-photo-wrap');
        const png2Wrap = document.getElementById('png2-wrap');
        const sections = Array.from(document.querySelectorAll('.snap-section'));

        let currentSectionIdx = 0;
        let isAutoScrolling = false;
        let scrollCooldownUntil = 0;

        function applySectionPhotosProgress(p1, p2, p3) {
            const isSmall = window.innerWidth <= 960;

            // Section 1: oillamp.png + PNG1.png
            const c1 = clamp01(p1);
            const op1 = clamp01(c1 * 1.35);
            if (oillampWrap) {
                const xLamp = -100 + c1 * 100;
                oillampWrap.style.opacity = op1.toFixed(3);
                oillampWrap.style.transform = `translate3d(${xLamp.toFixed(3)}%, 0, 0)`;
            }
            if (png1Wrap) {
                const xPng1 = -115 + c1 * (115 - 16);
                const rotPng1 = -15 + c1 * 30;
                png1Wrap.style.opacity = op1.toFixed(3);
                png1Wrap.style.transform = isSmall
                    ? `translate3d(${xPng1.toFixed(3)}%, 0, 0) rotate(${rotPng1.toFixed(2)}deg)`
                    : `translate3d(${xPng1.toFixed(3)}%, -50%, 0) rotate(${rotPng1.toFixed(2)}deg)`;
            }

            // Section 2 (Lineage section — couple2.png & couple.png):
            const c2 = clamp01(p2);
            const op2 = clamp01(c2 * 1.35);
            if (couple2Wrap) {
                const xLeft = -115 + c2 * (115 - 20);
                const rotLeft = 20 + c2 * 40;
                couple2Wrap.style.opacity = op2.toFixed(3);
                couple2Wrap.style.transform = isSmall
                    ? `translate3d(${xLeft.toFixed(3)}%, 0, 0) rotate(${rotLeft.toFixed(2)}deg)`
                    : `translate3d(${xLeft.toFixed(3)}%, -50%, 0) rotate(${rotLeft.toFixed(2)}deg)`;
            }
            if (coupleWrap) {
                const xRight = 105 - c2 * (105 - 23);
                coupleWrap.style.opacity = op2.toFixed(3);
                coupleWrap.style.transform = isSmall
                    ? `translate3d(${xRight.toFixed(3)}%, 0, 0)`
                    : `translate3d(${xRight.toFixed(3)}%, -50%, 0)`;
            }

            // Section 4 (Baraat Schedule — PNG2.png):
            const c3 = clamp01(p3);
            const op3 = clamp01(c3 * 1.35);
            if (png2Wrap) {
                const xPng2 = 100 - c3 * 100;
                const rotPng2 = 12 - c3 * 12;
                png2Wrap.style.opacity = op3.toFixed(3);
                png2Wrap.style.transform = `translate3d(${xPng2.toFixed(3)}%, -50%, 0) rotate(${rotPng2.toFixed(2)}deg)`;
            }
        }

        function getSectionTargetY(idx) {
            const sec = sections[idx];
            if (!sec) return 0;
            if (idx === 0) return 0;
            const rect = sec.getBoundingClientRect();
            const docTop = rect.top + (window.scrollY || window.pageYOffset || 0);
            const vh = window.innerHeight;
            const maxScroll = Math.max(0, document.documentElement.scrollHeight - vh);
            return Math.max(0, Math.min(maxScroll, Math.round(docTop)));
        }

        function animateScrollToSection(targetIdx) {
            if (targetIdx < 0 || targetIdx >= sections.length || targetIdx === currentSectionIdx) return;
            if (isAutoScrolling) return;

            const prevIdx = currentSectionIdx;
            isAutoScrolling = true;
            currentSectionIdx = targetIdx;

            const startY = window.scrollY || window.pageYOffset || 0;
            const endY = getSectionTargetY(targetIdx);
            const distance = endY - startY;

            const involvesPhotoSec = ([1, 2, 4].includes(targetIdx) || [1, 2, 4].includes(prevIdx));
            const duration = involvesPhotoSec ? 2350 : 1650;

            const startP1 = currentPhoto1P;
            const endP1 = (targetIdx === 1) ? 1 : 0;
            const startP2 = currentPhoto2P;
            const endP2 = (targetIdx === 2) ? 1 : 0;
            const startP3 = currentPhoto3P;
            const endP3 = (targetIdx === 4) ? 1 : 0;
            const startTime = performance.now();

            function step(now) {
                const elapsed = now - startTime;
                const t = Math.min(1, elapsed / duration);
                const ease = involvesPhotoSec ? easeInOutQuart(t) : easeInOutCubic(t);

                window.scrollTo(0, startY + distance * ease);

                currentPhoto1P = startP1 + (endP1 - startP1) * ease;
                currentPhoto2P = startP2 + (endP2 - startP2) * ease;
                currentPhoto3P = startP3 + (endP3 - startP3) * ease;
                applySectionPhotosProgress(currentPhoto1P, currentPhoto2P, currentPhoto3P);

                if (t < 1) {
                    requestAnimationFrame(step);
                } else {
                    window.scrollTo(0, endY);
                    currentPhoto1P = endP1;
                    currentPhoto2P = endP2;
                    currentPhoto3P = endP3;
                    applySectionPhotosProgress(currentPhoto1P, currentPhoto2P, currentPhoto3P);
                    isAutoScrolling = false;
                    scrollCooldownUntil = performance.now() + 250;
                }
            }
            requestAnimationFrame(step);
        }

        function stepSection(dir) {
            if (!isCurtainOpening || isAutoScrolling) return;
            if (performance.now() < scrollCooldownUntil) return;
            const nextIdx = Math.max(0, Math.min(sections.length - 1, currentSectionIdx + dir));
            if (nextIdx !== currentSectionIdx) {
                animateScrollToSection(nextIdx);
            }
        }

        window.addEventListener('wheel', (e) => {
            const inTable = e.target.closest('#schedule-scroll-wrap');
            if (inTable && window.innerWidth > 768 && Math.abs(e.deltaX) > Math.abs(e.deltaY)) return;

            e.preventDefault();
            if (!isCurtainOpening || isAutoScrolling) return;
            if (performance.now() < scrollCooldownUntil) return;

            if (Math.abs(e.deltaY) >= 4) {
                stepSection(e.deltaY > 0 ? 1 : -1);
            }
        }, { passive: false });

        let touchStartX = 0, touchStartY = 0, touchInTable = false, touchTriggered = false;
        window.addEventListener('touchstart', (e) => {
            if (e.touches.length !== 1) return;
            touchStartX = e.touches[0].clientX;
            touchStartY = e.touches[0].clientY;
            touchInTable = !!e.target.closest('#schedule-scroll-wrap');
            touchTriggered = false;
        }, { passive: true });

        window.addEventListener('touchmove', (e) => {
            if (e.touches.length !== 1) return;
            const dx = touchStartX - e.touches[0].clientX;
            const dy = touchStartY - e.touches[0].clientY;

            if (touchInTable && window.innerWidth > 768 && Math.abs(dx) > Math.abs(dy)) return;

            e.preventDefault();

            if (!isCurtainOpening || isAutoScrolling || performance.now() < scrollCooldownUntil) {
                return;
            }

            if (Math.abs(dy) > 14 && !touchTriggered) {
                touchTriggered = true;
                stepSection(dy > 0 ? 1 : -1);
            }
        }, { passive: false });

        window.addEventListener('keydown', (e) => {
            if (!isCurtainOpening) {
                if (['ArrowDown', 'ArrowUp', 'PageDown', 'PageUp', ' ', 'Home', 'End'].includes(e.key)) {
                    e.preventDefault();
                }
                return;
            }
            if (e.key === 'ArrowDown' || e.key === 'PageDown' || e.key === ' ') {
                e.preventDefault();
                stepSection(1);
            } else if (e.key === 'ArrowUp' || e.key === 'PageUp') {
                e.preventDefault();
                stepSection(-1);
            } else if (e.key === 'Home') {
                e.preventDefault();
                animateScrollToSection(0);
            } else if (e.key === 'End') {
                e.preventDefault();
                animateScrollToSection(sections.length - 1);
            }
        });

        // ============================================================
        // 6. DARK RED SECONDARY THEME TRANSITION
        // ============================================================
        function setSecondaryThemeActive(isActive) {
            if (isActive) {
                secondaryBackdrop.classList.add('secondary-active');
                document.body.classList.add('on-secondary-theme');
            } else {
                secondaryBackdrop.classList.remove('secondary-active');
                document.body.classList.remove('on-secondary-theme');
            }
        }

        function checkSecondaryThemeTransition() {
            if (!isCurtainOpening) return;
            const p2Rect = part2Section.getBoundingClientRect();
            const enteringSecondary = (currentSectionIdx >= 2) || (p2Rect.top <= window.innerHeight * 0.58);
            setSecondaryThemeActive(enteringSecondary);
        }

        let decorLoopActive = false;
        function renderDecorFrame(now) {
            if (!decorLoopActive) return;
            const timeSec = now / 1000;
            const scrollY = window.scrollY || window.pageYOffset || 0;

            checkSecondaryThemeTransition();
            renderBaraatCurtains(timeSec, currentPhoto1P);

            bgCtx.clearRect(0, 0, dW, dH);
            fgCtx.clearRect(0, 0, dW, dH);

            // 1. Background Side-Framed Parallax Sprites
            const bgWrapH = dH + 180;
            for (let i = 0; i < bgParticles.length; i++) {
                const p = bgParticles[i];
                const rawY = p.yFrac * bgWrapH - scrollY * 0.15;
                const wrappedY = ((rawY % bgWrapH) + bgWrapH) % bgWrapH - 90;
                const y = wrappedY + Math.sin(timeSec * p.floatSpeed + p.phase) * p.floatAmp;
                const x = p.xFrac * dW + Math.cos(timeSec * 0.65 + p.phase) * p.swayAmp;

                let popScale = 1, popRot = 0;
                if (p.popStart > 0) {
                    const pt = (now - p.popStart) / 600;
                    if (pt < 1) {
                        popScale = 1 + Math.sin(pt * Math.PI) * 0.65;
                        popRot = Math.sin(pt * Math.PI * 2) * 0.28;
                    } else {
                        p.popStart = 0;
                    }
                }

                p.lastX = x;
                p.lastY = y;

                const drawSize = (p.sizePx * (112 / 64));
                const flapX = p.type === 'butterfly' ? (0.625 + 0.375 * Math.sin(timeSec * 10.5 + p.flapPhase)) : 1;

                bgCtx.save();
                bgCtx.globalAlpha = p.alpha;
                bgCtx.translate(x, y);
                if (popRot !== 0) bgCtx.rotate(popRot);
                bgCtx.scale(popScale * flapX, popScale);
                bgCtx.drawImage(p.sprite, -drawSize * 0.5, -drawSize * 0.5, drawSize, drawSize);
                bgCtx.restore();
            }

            // 2. V-Formation Pencil Bird Flocks (Warm champagne cream/gold on Bright Red & Dark Red)
            const birdColor = 'rgb(255, 236, 194)';

            for (let f = 0; f < birdFlocks.length; f++) {
                const fl = birdFlocks[f];
                const prog = ((timeSec + fl.timeOffset) % fl.duration) / fl.duration;
                const fx = fl.isRight
                    ? (-0.15 * dW + prog * (1.30 * dW))
                    : (1.15 * dW - prog * (1.30 * dW));
                const fy = (fl.yBaseFrac * dH) + (0.15 * dH) - prog * (0.30 * dH);
                const tilt = fl.isRight ? -0.17 : 0.17;

                for (let b = 0; b < fl.birds.length; b++) {
                    const bd = fl.birds[b];
                    const bx = fx + bd.xOff;
                    const by = fy + bd.yOff + Math.sin(timeSec * 2.6 + bd.flapPhase) * 6;

                    let popScale = 1, popRot = 0;
                    if (bd.popStart > 0) {
                        const pt = (now - bd.popStart) / 600;
                        if (pt < 1) {
                            popScale = 1 + Math.sin(pt * Math.PI) * 0.65;
                            popRot = Math.sin(pt * Math.PI * 2) * 0.28;
                        } else {
                            bd.popStart = 0;
                        }
                    }

                    bd.lastX = bx;
                    bd.lastY = by;

                    if (bx < -80 || bx > dW + 80 || by < -80 || by > dH + 80) continue;

                    const flap = Math.sin(timeSec * 6.3 + bd.flapPhase) * 0.5 + 0.5;
                    const tipY = -12 + flap * 26;
                    const ctrlY = -8 + flap * 13;

                    bgCtx.save();
                    bgCtx.globalAlpha = 0.55;
                    bgCtx.translate(bx, by);
                    bgCtx.rotate(tilt + popRot);
                    bgCtx.scale(bd.scale * popScale, bd.scale * popScale);
                    bgCtx.strokeStyle = birdColor;
                    bgCtx.lineWidth = 3.2;
                    bgCtx.lineCap = 'round';
                    bgCtx.lineJoin = 'round';
                    bgCtx.beginPath();
                    bgCtx.moveTo(-26, tipY);
                    bgCtx.quadraticCurveTo(-12, ctrlY, 0, 2);
                    bgCtx.quadraticCurveTo(12, ctrlY, 26, tipY);
                    bgCtx.stroke();
                    bgCtx.restore();
                }
            }

            // 3. Foreground Side-Framed Parallax Sprites
            const fgWrapH = dH + 220;
            for (let i = 0; i < fgParticles.length; i++) {
                const p = fgParticles[i];
                const rawY = p.yFrac * fgWrapH - scrollY * 1.40;
                const wrappedY = ((rawY % fgWrapH) + fgWrapH) % fgWrapH - 110;
                const y = wrappedY + Math.sin(timeSec * p.floatSpeed + p.phase) * p.floatAmp;
                const x = p.xFrac * dW + Math.cos(timeSec * 0.55 + p.phase) * p.swayAmp;

                let popScale = 1, popRot = 0;
                if (p.popStart > 0) {
                    const pt = (now - p.popStart) / 600;
                    if (pt < 1) {
                        popScale = 1 + Math.sin(pt * Math.PI) * 0.65;
                        popRot = Math.sin(pt * Math.PI * 2) * 0.28;
                    } else {
                        p.popStart = 0;
                    }
                }

                p.lastX = x;
                p.lastY = y;

                const drawSize = (p.sizePx * (112 / 64));
                const flapX = p.type === 'butterfly' ? (0.625 + 0.375 * Math.sin(timeSec * 10.5 + p.flapPhase)) : 1;

                fgCtx.save();
                fgCtx.globalAlpha = p.alpha;
                fgCtx.translate(x, y);
                if (popRot !== 0) fgCtx.rotate(popRot);
                fgCtx.scale(popScale * flapX, popScale);
                fgCtx.drawImage(p.sprite, -drawSize * 0.5, -drawSize * 0.5, drawSize, drawSize);
                fgCtx.restore();
            }

            requestAnimationFrame(renderDecorFrame);
        }

        // ============================================================
        // 7. SCHEDULE TABLE SLIDE ARROWS (Desktop Narrow Screens Only)
        // ============================================================
        const scheduleScrollWrap = document.getElementById('schedule-scroll-wrap');
        const tableSlideBar = document.getElementById('table-slide-bar');
        const slideLeftBtn = document.getElementById('slide-left-btn');
        const slideRightBtn = document.getElementById('slide-right-btn');

        function updateTableSlideBar() {
            if (!scheduleScrollWrap || !tableSlideBar) return;
            if (window.innerWidth <= 768) {
                tableSlideBar.classList.remove('needs-scroll');
                return;
            }
            const maxScroll = scheduleScrollWrap.scrollWidth - scheduleScrollWrap.clientWidth;
            if (maxScroll > 6) {
                tableSlideBar.classList.add('needs-scroll');
                const cur = scheduleScrollWrap.scrollLeft;
                slideLeftBtn.classList.toggle('at-edge', cur <= 2);
                slideRightBtn.classList.toggle('at-edge', cur >= maxScroll - 2);
            } else {
                tableSlideBar.classList.remove('needs-scroll');
            }
        }

        function slideSchedule(delta, e) {
            if (e) e.stopPropagation();
            if (!scheduleScrollWrap) return;
            scheduleScrollWrap.scrollBy({ left: delta, behavior: 'smooth' });
        }

        if (scheduleScrollWrap) {
            scheduleScrollWrap.addEventListener('scroll', updateTableSlideBar, { passive: true });
        }
        window.addEventListener('load', updateTableSlideBar);
        window.addEventListener('resize', () => {
            resizeDecorCanvases();
            resizeBaraatCurtainCanvas();
            updateTableSlideBar();
            applySectionPhotosProgress(currentPhoto1P, currentPhoto2P, currentPhoto3P);
            if (isCurtainOpening && !isAutoScrolling) {
                window.scrollTo(0, getSectionTargetY(currentSectionIdx));
            }
        });

        // ============================================================
        // 8. BIDIRECTIONAL BLUR-IN-FADE-IN SCROLL OBSERVER
        // ============================================================
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                const el = entry.target;
                if (entry.isIntersecting) {
                    if (el.classList.contains('fade-up')) { el.classList.add('visible-up'); }
                    if (el.classList.contains('ink-trigger')) { el.classList.add('visible-ink'); }
                    if (el.classList.contains('type-fade')) {
                        el.classList.add('visible-fade');
                        typeWriterFadeIn(el);
                    }
                } else {
                    if (el.classList.contains('fade-up')) { el.classList.remove('visible-up'); }
                    if (el.classList.contains('ink-trigger')) { el.classList.remove('visible-ink'); }
                    if (el.classList.contains('type-fade')) {
                        el.classList.remove('visible-fade');
                    }
                }
            });
        }, { threshold: 0.10 });

        function openCurtains() {
            if (isCurtainOpening) return;
            isCurtainOpening = true;
            curtainOpenTime = performance.now();
            curtainWrapper.classList.add('opened');

            setTimeout(() => {
                fitBismillah();
                resizeBaraatCurtainCanvas();
                updateTableSlideBar();
                applySectionPhotosProgress(0, 0, 0);
                mainContent.classList.add('site-revealed');

                bgDecorCanvas.classList.add('decor-revealed');
                fgDecorCanvas.classList.add('decor-revealed');
                if (!decorLoopActive) {
                    decorLoopActive = true;
                    requestAnimationFrame(renderDecorFrame);
                }

                document.querySelectorAll('.obs').forEach(el => observer.observe(el));

                setTimeout(() => {
                    mainContent.style.filter = 'none';
                    mainContent.style.transform = 'none';
                }, 1700);
            }, 1000);
        }

        // ============================================================
        // 9. INTERACTIVE TAP / CLICK HANDLER
        // ============================================================
        document.addEventListener('click', function(e) {
            if (!isCurtainOpening) return;
            if (e.target.closest('.slide-arrow-btn')) return;

            const target = e.target.closest('.interactive-emoji');
            if (target) {
                target.classList.remove('pop-anim');
                void target.offsetWidth;
                target.classList.add('pop-anim');
                return;
            }

            const cx = e.clientX;
            const cy = e.clientY;
            const now = performance.now();

            for (let i = fgParticles.length - 1; i >= 0; i--) {
                const p = fgParticles[i];
                const dx = cx - p.lastX, dy = cy - p.lastY;
                const rad = Math.max(24, p.sizePx * 0.65);
                if (dx * dx + dy * dy <= rad * rad) {
                    p.popStart = now;
                    return;
                }
            }
            for (let f = 0; f < birdFlocks.length; f++) {
                const birds = birdFlocks[f].birds;
                for (let b = 0; b < birds.length; b++) {
                    const bd = birds[b];
                    const dx = cx - bd.lastX, dy = cy - bd.lastY;
                    if (dx * dx + dy * dy <= 32 * 32) {
                        bd.popStart = now;
                        return;
                    }
                }
            }
            for (let i = bgParticles.length - 1; i >= 0; i--) {
                const p = bgParticles[i];
                const dx = cx - p.lastX, dy = cy - p.lastY;
                const rad = Math.max(22, p.sizePx * 0.7);
                if (dx * dx + dy * dy <= rad * rad) {
                    p.popStart = now;
                    return;
                }
            }
        });

        // ============================================================
        // 10. TYPEWRITER "FADE-IN" LOGIC
        // ============================================================
        function typeWriterFadeIn(el) {
            if(el.dataset.typed) return;
            el.dataset.typed = true;
            let text = el.getAttribute('data-text');
            el.innerHTML = '';
            let chars = text.split('');
            let spans = [];
            chars.forEach(char => {
                if (char === ' ') {
                    el.appendChild(document.createTextNode(' '));
                } else {
                    let span = document.createElement('span');
                    span.textContent = char;
                    span.style.opacity = '0';
                    span.style.transition = 'opacity 0.5s ease-in-out';
                    el.appendChild(span);
                    spans.push(span);
                }
            });
            let i = 0;
            let timer = setInterval(() => {
                if (i < spans.length) { spans[i].style.opacity = '1'; i++; }
                else { clearInterval(timer); }
            }, 30);
        }
    </script>
</body>
</html>
""".replace("__OIL_LAMP_HTML__", oil_lamp_html).replace("__PNG1_HTML__", png1_html).replace("__COUPLE2_HTML__", couple2_html).replace("__COUPLE_HTML__", couple_html).replace("__PNG2_HTML__", png2_html)

components.html(html_content, scrolling=True)
