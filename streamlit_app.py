import time
import streamlit as st

st.set_page_config(
    page_title="Happy Birthday, My Spider-Boy! 🕸️❤️",
    page_icon="🕸️",
    layout="centered",
)

# --- CSS TEMA SPIDER-MAN (BIRU TUA, MERAH, HITAM, PUTIH) & TRANSISI ---
st.markdown(
    """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Fredoka:wght@400;600;700&family=Plus+Jakarta+Sans:wght@400;600;700&display=swap');

    .stApp {
        background: radial-gradient(circle at top right, #990011 0%, #07132a 42%, #05070c 100%);
        color: #ffffff;
        font-family: 'Plus Jakarta Sans', sans-serif;
    }

    h1, h2, h3, .spidey-title {
        font-family: 'Fredoka', sans-serif;
        letter-spacing: 0.5px;
    }

    @keyframes fadeSlideUp {
        0% {
            opacity: 0;
            transform: translateY(18px) scale(0.98);
        }
        100% {
            opacity: 1;
            transform: translateY(0) scale(1);
        }
    }

    .transition-card {
        background: linear-gradient(145deg, rgba(10, 25, 58, 0.92), rgba(8, 11, 20, 0.95));
        border: 2px solid #e62429;
        box-shadow: 0 10px 30px rgba(230, 36, 41, 0.25), inset 0 0 18px rgba(30, 115, 255, 0.18);
        border-radius: 22px;
        padding: 26px 28px;
        margin-top: 14px;
        margin-bottom: 18px;
        animation: fadeSlideUp 0.55s cubic-bezier(0.22, 1, 0.36, 1) both;
    }

    .badge-spidey {
        display: inline-block;
        background-color: #e62429;
        color: #ffffff;
        font-weight: 700;
        font-size: 0.78rem;
        padding: 5px 12px;
        border-radius: 999px;
        border: 1px solid #ffffff;
        margin-bottom: 10px;
        text-transform: uppercase;
    }

    .letter-text {
        color: #f8fafc;
        font-size: 1.03rem;
        line-height: 1.78;
    }

    .letter-text em {
        color: #7cc4ff;
        font-style: italic;
    }

    .quote-box {
        background-color: rgba(230, 36, 41, 0.15);
        border-left: 4px solid #e62429;
        border-radius: 10px;
        padding: 12px 16px;
        margin: 14px 0;
        color: #ffffff;
        font-weight: 600;
    }

    /* Tombol Streamlit */
    .stButton > button {
        background: linear-gradient(90deg, #e62429 0%, #b31217 100%);
        color: #ffffff !important;
        border: 2px solid #ffffff;
        border-radius: 14px;
        font-family: 'Fredoka', sans-serif;
        font-weight: 600;
        padding: 0.55rem 1.1rem;
        transition: all 0.25s ease;
    }

    .stButton > button:hover {
        transform: translateY(-2px) scale(1.02);
        background: linear-gradient(90deg, #1652b8 0%, #0b2c66 100%);
        border-color: #ffffff;
        box-shadow: 0 6px 18px rgba(22, 82, 184, 0.5);
    }

    /* Radio / navigasi */
    div[role="radiogroup"] label {
        background-color: rgba(11, 28, 66, 0.85);
        border: 1px solid rgba(255, 255, 255, 0.25);
        border-radius: 12px;
        padding: 6px 14px;
        color: #ffffff !important;
        transition: 0.2s ease;
    }
</style>
""",
    unsafe_allow_html=True,
)

# --- INISIALISASI STATE ---
if "page" not in st.session_state:
    st.session_state.page = "Opening"
if "meter" not in st.session_state:
    st.session_state.meter = 100

pages = ["Opening", "1 Year Story", "Tom & Jerry Mode", "Birthday Wish"]


def go_to(target_page: str):
    st.session_state.page = target_page
    with st.spinner("🕸️ *Thwip!* Lagi nyamber ke halaman berikutnya..."):
        time.sleep(0.25)


# --- HEADER ---
st.markdown(
    """
<div class="transition-card" style="text-align:center; padding: 22px;">
    <div class="badge-spidey">🕷️ Friendly Neighborhood Birthday App</div>
    <h1 style="margin: 4px 0; font-size: 2.1rem; color: #ffffff;">
        Happy Birthday, Sayangku! <span style="color:#ff4b52;">❤️🕸️</span>
    </h1>
    <p style="color:#cbd5e1; margin:0; font-size:0.95rem;">
        No multiverse needed—di semesta mana pun, aku tetap milih kamu buat jadi <em>my favorite person</em>.
    </p>
</div>
""",
    unsafe_allow_html=True,
)

# --- PEMUTAR LAGU: PAUL PARTOHAP - THANK YOU FOR LOVING ME ---
with st.expander("🎵 Soundtrack Mode: *Thank You for Loving Me* — Paul Partohap", expanded=True):
    st.write(
        "Putar dulu lagunya biar *vibe*-nya makin dapet pas baca satu per satu bagiannya ya! 🎧✨"
    )
    tab_file, tab_yt = st.tabs(["📁 File MP3 Lokal", "▶️ Link YouTube"])

    with tab_file:
        audio_file = "thank_you_for_loving_me.mp3"
        try:
            with open(audio_file, "rb") as f:
                st.audio(f.read(), format="audio/mp3")
        except FileNotFoundError:
            st.info(
                "Taruh file **`thank_you_for_loving_me.mp3`** di folder yang sama dengan `app.py` supaya langsung bisa diputar di sini—atau pakai tab **Link YouTube** di sebelah!"
            )

    with tab_yt:
        st.video("https://www.youtube.com/results?search_query=Paul+Partohap+Thank+You+for+Loving+Me")
        st.caption("Tips: ganti URL di atas dengan link langsung video/audio Paul Partohap - Thank You for Loving Me kalau mau langsung embed spesifik.")

# --- NAVIGASI TRANSISI ---
selected = st.radio(
    "Pilih bab transisi:",
    pages,
    index=pages.index(st.session_state.page),
    horizontal=True,
    label_visibility="collapsed",
)
if selected != st.session_state.page:
    go_to(selected)

# --- KONTEN PER HALAMAN ---
current = st.session_state.page

if current == "Opening":
    st.markdown(
        """
    <div class="transition-card">
        <div class="badge-spidey">Part 01 • How Did I Get This Lucky?</div>
        <h2 style="color:#ffffff; margin-top:0;">Happy Birthday, Sayangku! 🎂🕸️</h2>
        <div class="letter-text">
            <p>
                Happy birthday, sayangku! I really couldn't let today pass without writing something a little extra for you—karena kamu itu spesial banget buat aku, lebih dari sekadar pacar yang nge-date bareng atau saling kirim <em>reels</em> lucu tengah malam.
            </p>
            <p>
                Jujur ya, kadang aku suka mikir sendiri, <em>how did I get this lucky?</em> Dari sekian banyak orang di dunia ini, semesta somehow mempertemukan aku sama kamu, dan makin ke sini aku ngerasa <em>I’m the luckiest person alive</em> bisa manggil kamu <em>mine</em>.
            </p>
        </div>
        <div class="quote-box">
            🕷️ Spidey Sense Check: Terdeteksi 100% rasa sayang yang nggak bisa di-cancel.
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )
    if st.button("Lanjut ke Cerita 1 Tahun ➡️", use_container_width=True):
        go_to("1 Year Story")
        st.rerun()

elif current == "1 Year Story":
    st.markdown(
        """
    <div class="transition-card">
        <div class="badge-spidey">Part 02 • One Whole Year Together</div>
        <h2 style="color:#ffffff; margin-top:0;">Makasih Udah Mau Nemenin 1 Tahun Ini 💙❤️</h2>
        <div class="letter-text">
            <p>
                Makasih banyak ya udah mau nemenin aku melewati satu tahun ini. <em>One whole year</em> bareng kamu rasanya cepet banget tapi juga penuh cerita yang nggak bakal aku lupain.
            </p>
            <p>
                <em>Thank you for staying</em>, buat sabar ngadepin <em>mood</em> aku yang kadang naik turun kayak <em>rollercoaster</em>, buat tetep ngedengerin cerita receh aku padahal kamu mungkin lagi capek juga, dan buat selalu ada di saat aku butuh <em>support system</em>. <em>Having you by my side through this past year</em> bikin hari-hari yang berat kerasa jauh lebih ringan, dan hari-hari biasa jadi punya alasan buat senyum sendiri.
            </p>
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )
    col1, col2 = st.columns(2)
    with col1:
        if st.button("⬅️ Kembali", use_container_width=True):
            go_to("Opening")
            st.rerun()
    with col2:
        if st.button("Lanjut ke Mode Lucu ➡️", use_container_width=True):
            go_to("Tom & Jerry Mode")
            st.rerun()

elif current == "Tom & Jerry Mode":
    st.markdown(
        """
    <div class="transition-card">
        <div class="badge-spidey">Part 03 • Receh & Absurd Alert</div>
        <h2 style="color:#ffffff; margin-top:0;"><em>Tom & Jerry</em> Versi <em>Soft</em> 😂🕸️</h2>
        <div class="letter-text">
            <p>
                Lucunya tuh, kita ini kadang kayak <em>tom and jerry</em> versi <em>soft</em>, kadang saling nge-roasting pakai candaan absurd, tapi ujung-ujungnya nyariin juga kalau lama nggak ngobrol.
            </p>
            <p>
                Kamu itu <em>my favorite notification, my safe place</em>, sekaligus orang yang paling gampang bikin aku ketawa gara-gara hal-hal random yang nggak masuk akal. <em>Honestly, life with you is never boring</em>—ada aja tingkah atau celotehan kamu yang bikin aku geleng-geleng kepala tapi makin sayang.
            </p>
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )

    st.markdown("**🎛️ Mini Game Receh: Cek Kadar Sayang Hari Ini**")
    if st.button("💥 Tambah Kadar Sayang (+100%)"):
        st.session_state.meter += 100
        st.balloons()

    st.progress(min(st.session_state.meter % 1000 / 1000, 1.0))
    st.markdown(
        f"<p style='color:#7cc4ff; font-weight:700;'>Kadar Sayang Saat Ini: {st.session_state.meter}% (Udah tembus batas Spider-Verse!)</p>",
        unsafe_allow_html=True,
    )

    col1, col2 = st.columns(2)
    with col1:
        if st.button("⬅️ Kembali", use_container_width=True):
            go_to("1 Year Story")
            st.rerun()
    with col2:
        if st.button("Buka Ucapan Penutup ➡️", use_container_width=True):
            go_to("Birthday Wish")
            st.rerun()

elif current == "Birthday Wish":
    st.markdown(
        """
    <div class="transition-card">
        <div class="badge-spidey">Part 04 • Forever & Always</div>
        <h2 style="color:#ffffff; margin-top:0;">Thank You for Choosing to Be Mine ❤️</h2>
        <div class="letter-text">
            <p>
                Sekali lagi, <em>thank you so much for choosing to be my boyfriend</em> selama ini. Terima kasih udah nerima aku apa adanya, udah ngasih banyak <em>warmth, patience,</em> dan rasa nyaman yang jarang banget aku temuin.
            </p>
            <p>
                Di umur kamu yang baru ini, aku cuma berharap kamu makin sehat, makin lancar segala urusan dan impian kamu, makin bahagia, dan semoga kita bisa ngelewatin lebih banyak tahun lagi bareng-bareng. <em>Happy birthday, my love—I’m so grateful for you, today and always.</em>
            </p>
        </div>
        <div class="quote-box">
            🕸️ With great birthday comes great cuddles &amp; traktiran. Happy level up, sayang!
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )
    if st.button("🔄 Ulang dari Awal", use_container_width=True):
        go_to("Opening")
        st.rerun()
