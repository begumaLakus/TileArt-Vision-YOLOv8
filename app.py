import streamlit as st
from ultralytics import YOLO
from PIL import Image

# ==================================================
# PAGE CONFIG
# ==================================================
st.set_page_config(
    page_title="Çini Motiflerinin Sessiz Anlatısı",
    page_icon="🌷",
    layout="wide"
)

# ==================================================
# GLOBAL CSS — İznik çini paletinden ilham alan tema
# (turkuaz, kobalt lacivert, mercan kırmızısı, fildişi zemin)
# ==================================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Inter:wght@400;500;600&display=swap');

:root {
    --cream: #FAF6ED;
    --card: #FFFFFF;
    --ink: #1E2A32;
    --muted: #5C6B72;
    --turquoise: #0E7C86;
    --turquoise-dark: #0A5E66;
    --navy: #163A5C;
    --coral: #C1443B;
    --border: #E7E1D2;
}

html, body, [class*="css"] { font-family: 'Inter', -apple-system, sans-serif; }

.stApp { background-color: var(--cream); color: var(--ink); }
#MainMenu, footer, header { visibility: hidden; }

/* İnce çini-şeridi üst bant */
.tile-band {
    height: 6px;
    width: 100%;
    background: linear-gradient(90deg, var(--turquoise) 0%, var(--turquoise) 33%, var(--navy) 33%, var(--navy) 66%, var(--coral) 66%, var(--coral) 100%);
    margin: -1rem -1rem 0 -1rem;
    width: calc(100% + 2rem);
}

/* HERO */
.hero-wrap { max-width: 760px; margin: 0 auto; padding: 3.5rem 1rem 2rem 1rem; text-align: center; }
.eyebrow {
    font-size: 0.78rem; letter-spacing: 0.14em; text-transform: uppercase;
    color: var(--turquoise-dark); font-weight: 600; margin-bottom: 0.9rem;
}
.hero-title {
    font-family: 'Playfair Display', serif; font-weight: 700;
    font-size: 2.6rem; color: var(--navy); line-height: 1.25; margin: 0;
}
.hero-subtitle { font-size: 1.05rem; color: var(--muted); margin-top: 0.8rem; }

/* KARTLAR */
.panel {
    max-width: 760px; margin: 0 auto 1.75rem auto; background: var(--card);
    border: 1px solid var(--border); border-radius: 14px; overflow: hidden;
    box-shadow: 0 1px 3px rgba(22, 58, 92, 0.06);
}
.panel-accent { height: 4px; background: linear-gradient(90deg, var(--turquoise), var(--navy), var(--coral)); }
.panel-body { padding: 1.75rem 2rem; }

/* YÜKLEME ALANI BAŞLIĞI */
.upload-heading { font-weight: 600; color: var(--navy); font-size: 1.05rem; margin-bottom: 0.25rem; }
.upload-caption { color: var(--muted); font-size: 0.9rem; margin-bottom: 1rem; }

[data-testid="stFileUploaderDropzone"] {
    background-color: #FCFAF4; border: 1.5px dashed var(--border); border-radius: 10px;
}
[data-testid="stFileUploaderDropzone"]:hover { border-color: var(--turquoise); }

/* GÖRSEL ÖNİZLEME */
.preview-body { display: flex; flex-direction: column; align-items: center; }
.preview-body [data-testid="stImage"] { max-width: 420px; margin: 0 auto; }
.preview-body [data-testid="stImage"] img { border-radius: 10px; }
.preview-body .stButton { width: 100%; max-width: 420px; }
.preview-caption { text-align: center; color: var(--muted); font-size: 0.85rem; margin-top: 0.5rem; }

/* MOBİL */
@media (max-width: 640px) {
    .hero-wrap { padding: 2.25rem 1rem 1.5rem 1rem; }
    .hero-title { font-size: 1.85rem; }
    .hero-subtitle { font-size: 0.95rem; }
    .panel-body { padding: 1.25rem 1.35rem; }
    .motif-name { font-size: 1.3rem; }
    .footer-cols { gap: 1.5rem; }
}

/* BUTON */
.stButton > button {
    background-color: var(--navy); color: var(--cream); border: none; border-radius: 8px;
    padding: 0.6rem 1.6rem; font-weight: 600; font-size: 0.95rem; transition: background-color 0.15s ease;
}
.stButton > button:hover { background-color: var(--turquoise-dark); color: var(--cream); }

/* SONUÇ KARTI */
.motif-header { display: flex; align-items: baseline; justify-content: space-between; flex-wrap: wrap; gap: 0.5rem; }
.motif-name {
    font-family: 'Playfair Display', serif; font-weight: 700; font-size: 1.55rem; color: var(--navy);
}
.motif-name-en { color: var(--muted); font-size: 0.95rem; font-weight: 400; margin-left: 0.4rem; }
.confidence-pill {
    background: rgba(14, 124, 134, 0.1); color: var(--turquoise-dark); font-size: 0.78rem; font-weight: 600;
    padding: 0.25rem 0.65rem; border-radius: 999px; white-space: nowrap;
}
.motif-tagline { color: var(--ink); font-size: 1rem; margin-top: 0.6rem; font-weight: 500; }
.motif-section-label {
    font-size: 0.75rem; letter-spacing: 0.08em; text-transform: uppercase; font-weight: 600;
    color: var(--turquoise-dark); margin-top: 1.1rem; margin-bottom: 0.35rem;
}
.motif-text { color: var(--muted); line-height: 1.65; font-size: 0.95rem; }
.motif-divider { border: none; border-top: 1px solid var(--border); margin: 1.5rem 0; }

/* UYARI KARTI */
.notice-panel {
    max-width: 760px; margin: 0 auto 1.75rem auto; padding: 1.25rem 1.5rem; background: #FCF3E9;
    border: 1px solid #EAD9BE; border-radius: 12px; color: #7A5A2E; font-size: 0.92rem;
}

/* FOOTER */
.footer-wrap { max-width: 760px; margin: 3rem auto 2rem auto; padding-top: 2rem; border-top: 1px solid var(--border); }
.footer-cols { display: flex; gap: 3rem; flex-wrap: wrap; }
.footer-col { flex: 1; min-width: 220px; }
.footer-title { font-weight: 600; color: var(--navy); font-size: 0.85rem; text-transform: uppercase; letter-spacing: 0.06em; margin-bottom: 0.6rem; }
.footer-text { color: var(--muted); font-size: 0.9rem; line-height: 1.6; }
.footer-names { color: var(--muted); font-size: 0.9rem; line-height: 1.9; }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="tile-band"></div>', unsafe_allow_html=True)

# ==================================================
# HERO
# ==================================================
st.markdown("""
<div class="hero-wrap">
    <div class="eyebrow">Yapay Zekâ · Osmanlı Çini Sanatı</div>
    <div class="hero-title">Çini Motiflerinin Sessiz Anlatısı</div>
    <div class="hero-subtitle">Bir çini görseli yükleyin; motifi tanıyalım ve Osmanlı sanatındaki yerini birlikte keşfedelim.</div>
</div>
""", unsafe_allow_html=True)

# ==================================================
# MODEL
# ==================================================
MODEL_PATH = "runs/detect/train/weights/best.pt"

@st.cache_resource
def load_model():
    return YOLO(MODEL_PATH)

try:
    model = load_model()
except Exception:
    st.markdown(
        '<div class="notice-panel">Model yüklenemedi. <code>runs/detect/train/weights/best.pt</code> '
        'dosyasının proje klasöründe olduğundan emin olun.</div>',
        unsafe_allow_html=True,
    )
    st.stop()

# ==================================================
# MOTİF VERİSİ
# ==================================================
motifs = {
    "lale": {
        "en": "Tulip",
        "tagline": "Osmanlı süsleme sanatının en çok sevilen ve en güçlü sembollerinden biri.",
        "sembolizm": (
            "Tasavvufta lalenin Arapça yazılışındaki harfler \"Allah\" kelimesiyle aynı harflerden "
            "oluştuğu için motif, birlik ve ilahi zarafetin bir simgesi olarak görülür. Kırmızısı aşkı, "
            "beyazı ise saflığı çağrıştırır."
        ),
        "tarihce": (
            "16. yüzyılda İznik çinilerinde yaygınlaşan lale motifi, özellikle III. Ahmed döneminde "
            "(1718–1730) o kadar önemli hale gelmiştir ki bu döneme \"Lâle Devri\" adı verilmiştir. "
            "Topkapı Sarayı'nın çini panolarında ve pek çok Osmanlı camisinde sıkça karşımıza çıkar."
        ),
        "nerede": "Rüstem Paşa Camii, Topkapı Sarayı Harem Dairesi, Sultanahmet Camii çinilerinde görülebilir.",
    },
    "karanfil": {
        "en": "Carnation",
        "tagline": "Bereketin ve devamlılığın zarif bir ifadesi.",
        "sembolizm": (
            "Karanfil, bolluk, bereket ve yaşamın sürekliliğini simgeler. Genellikle lale ve gonca ile "
            "birlikte kompozisyonlarda kullanılarak doğanın döngüselliğine gönderme yapar."
        ),
        "tarihce": (
            "16. yüzyıl İznik çini üretiminin altın çağında, \"üç çiçek üslubu\" olarak bilinen "
            "kompozisyonlarda lale ve sümbülle birlikte en sık kullanılan motiflerden biri olmuştur."
        ),
        "nerede": "Süleymaniye Camii, Rüstem Paşa Camii ve pek çok İznik tabak ve vazo süslemesinde görülür.",
    },
    "cintemani": {
        "en": "Chintamani",
        "tagline": "Güç ve hükümranlığın kadim bir işareti.",
        "sembolizm": (
            "Genellikle üçgen dizilmiş üç yuvarlak ve altlarında dalgalı çift çizgilerden oluşan bu motif, "
            "güç, kudret ve hükümdarlığı simgeler."
        ),
        "tarihce": (
            "Kökeni Orta Asya ve Budist sanatına kadar uzanan çintemani, Timurlu ve İran sanatı üzerinden "
            "Osmanlı'ya geçmiş; saray kaftanlarında, kumaşlarda ve çinilerde sultanlık otoritesinin bir "
            "işareti olarak kullanılmıştır."
        ),
        "nerede": "Saray kaftanlarında, Topkapı Sarayı tekstil koleksiyonunda ve bazı İznik çinilerinde görülür.",
    },
    "smbl": {
        "en": "Hyacinth",
        "tagline": "Baharın ve yenilenmenin kokulu habercisi.",
        "sembolizm": (
            "Sümbül, divan şiirinde güzelin saçlarına benzetilerek işlenmiş; çini sanatında ise baharın "
            "gelişini ve yenilenmeyi simgeleyen zarif bir motif olarak yer almıştır."
        ),
        "tarihce": (
            "Lale ve karanfille birlikte 16. yüzyıl İznik \"çiçek üslubu\" kompozisyonlarının vazgeçilmez "
            "bir parçası olmuş, genellikle uzun ve eğri gövdesiyle panolara hareket katmak için kullanılmıştır."
        ),
        "nerede": "İznik tabaklarında ve cami çini panolarında lale ile karanfile eşlik ederken görülür.",
    },
}

# ==================================================
# YÜKLEME ALANI
# ==================================================
st.markdown('<div class="panel"><div class="panel-accent"></div><div class="panel-body">', unsafe_allow_html=True)
st.markdown('<div class="upload-heading">Bir çini görseli yükleyin</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="upload-caption">Yapay zekâ, görseldeki motifleri tanıyıp anlamlarını sizin için anlatsın.</div>',
    unsafe_allow_html=True,
)
uploaded_file = st.file_uploader(
    "Görsel yükleyin", type=["jpg", "jpeg", "png"], label_visibility="collapsed"
)
st.markdown('</div></div>', unsafe_allow_html=True)

if uploaded_file:
    image = Image.open(uploaded_file)

    st.markdown('<div class="panel"><div class="panel-accent"></div><div class="panel-body preview-body">', unsafe_allow_html=True)
    st.image(image, use_container_width=True)
    st.markdown('<div class="preview-caption">Yüklenen görsel</div>', unsafe_allow_html=True)
    st.write("")
    analyze_clicked = st.button("🔍 Analiz Et", use_container_width=True)
    st.markdown('</div></div>', unsafe_allow_html=True)

    if analyze_clicked:
        with st.spinner("Motifler analiz ediliyor..."):
            results = model.predict(source=image, conf=0.4)

            best_confidence = {}
            for box in results[0].boxes:
                cls_name = model.names[int(box.cls[0])]
                conf = float(box.conf[0])
                if cls_name not in best_confidence or conf > best_confidence[cls_name]:
                    best_confidence[cls_name] = conf

            detected = list(best_confidence.keys())

            if detected:
                cols = st.columns(len(detected))
                for col, d in zip(cols, detected):
                    info = motifs.get(d.lower())
                    with col:
                        st.markdown('<div class="panel"><div class="panel-accent"></div><div class="panel-body">', unsafe_allow_html=True)
                        if info:
                            st.markdown(f"""
                                <div class="motif-header">
                                    <span class="motif-name">{d.upper()}<span class="motif-name-en">· {info['en']}</span></span>
                                    <span class="confidence-pill">Güven %{best_confidence[d]*100:.0f}</span>
                                </div>
                                <div class="motif-tagline">{info['tagline']}</div>
                                <div class="motif-section-label">Sembolizm</div>
                                <div class="motif-text">{info['sembolizm']}</div>
                            """, unsafe_allow_html=True)
                            with st.expander("Tarihçe ve nerede görülür"):
                                st.markdown(f'<div class="motif-section-label">Tarihçe</div><div class="motif-text">{info["tarihce"]}</div>', unsafe_allow_html=True)
                                st.markdown(f'<div class="motif-section-label">Nerede Görülür</div><div class="motif-text">{info["nerede"]}</div>', unsafe_allow_html=True)
                        else:
                            st.markdown(f'<div class="motif-header"><span class="motif-name">{d.upper()}</span></div>', unsafe_allow_html=True)
                            st.markdown('<div class="motif-text">Bu motif için henüz kültürel bilgi eklenmedi.</div>', unsafe_allow_html=True)
                        st.markdown('</div></div>', unsafe_allow_html=True)
            else:
                st.markdown(
                    '<div class="notice-panel">Görselde tanımlı bir motif tespit edilemedi. '
                    'Daha net veya daha yakın çekilmiş bir görsel deneyebilirsiniz.</div>',
                    unsafe_allow_html=True,
                )

# ==================================================
# FOOTER
# ==================================================
st.markdown("""
<div class="footer-wrap">
    <div class="footer-cols">
        <div class="footer-col">
            <div class="footer-title">Hakkında</div>
            <div class="footer-text">
                Bu proje, çini sanatındaki motiflerin yapay zekâ ile tanınmasını ve kültürel
                anlamlarının dijital ortamda aktarılmasını amaçlamaktadır.
            </div>
        </div>
       
</div>
""", unsafe_allow_html=True)
