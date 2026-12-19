import streamlit as st

st.set_page_config(
    page_title="STORE | KOI Thé",
    page_icon="🧋",
    layout="wide",
)

# CSS tùy chỉnh theo phong cách tối giản, ấm áp của KOI Thé
st.markdown(
    """
    <style>
      .stApp {
        background-color: #f6f4ef;
        color: #1c1917;
      }
      .hero-title {
        font-size: 52px;
        font-weight: 700;
        letter-spacing: 0.04em;
        margin-bottom: 4px;
        color: #1c1917;
      }
      .hero-sub {
        color: #6e675f;
        font-size: 14px;
        letter-spacing: 0.12em;
        text-transform: uppercase;
        margin-bottom: 24px;
      }
      .store-card {
        background: #ffffff;
        border: 1px solid #dcd6cb;
        padding: 20px 22px;
        margin-bottom: 16px;
        min-height: 185px;
      }
      .brand-tag {
        font-size: 11px;
        letter-spacing: 0.12em;
        text-transform: uppercase;
        color: #b88b4a;
        font-weight: 600;
        margin-bottom: 6px;
      }
      .store-name {
        font-size: 20px;
        font-weight: 600;
        margin-bottom: 10px;
        color: #1c1917;
      }
      .store-meta {
        font-size: 13px;
        color: #6e675f;
        margin-bottom: 4px;
        line-height: 1.5;
      }
    </style>
    """,
    unsafe_allow_html=True,
)

STORES = [
    {
        "name": "Ten Lua",
        "brand": "KOI Thé",
        "country": "VIETNAM",
        "location": "Ho Chi Minh",
        "phone": "(+84) 28-7891-1088",
        "hours": "09:00-22:00",
        "address": "341 - 343 Ten Lua Street, An Lac Ward, Ho Chi Minh City, Vietnam",
    },
    {
        "name": "Nguyen Anh Thu",
        "brand": "KOI Thé",
        "country": "VIETNAM",
        "location": "Ho Chi Minh",
        "phone": "(+84) 28-7890-6988",
        "hours": "09:00-22:00",
        "address": "1452–1454 Nguyen Anh Thu, Ba Diem Commune, Ho Chi Minh City",
    },
    {
        "name": "Crescent Mall",
        "brand": "KOI Thé",
        "country": "VIETNAM",
        "location": "Ho Chi Minh",
        "phone": "(+84) 28-7890-8988",
        "hours": "07:00-21:00",
        "address": "GF-54, CRESCENT MALL, 101 Ton Dat Tien Avenue, Tan My Ward, Ho Chi Minh City",
    },
    {
        "name": "Tân Sơn Nhì",
        "brand": "KOI Thé",
        "country": "VIETNAM",
        "location": "Ho Chi Minh",
        "phone": "(+84) 28-7123-3388",
        "hours": "09:00-22:00",
        "address": "400 Tan Son Nhi Street, Tan Son Nhi Ward, Ho Chi Minh City",
    },
    {
        "name": "Republic Plaza",
        "brand": "KOI Café",
        "country": "VIETNAM",
        "location": "Ho Chi Minh",
        "phone": "(+84) 28-7305-8388",
        "hours": "09:00-22:00",
        "address": "Ground Floor, Republic Plaza Building, 18E Cong Hoa Street, Tan Son Nhat Ward, Ho Chi Minh City",
    },
    {
        "name": "Phan Trung",
        "brand": "KOI Thé",
        "country": "VIETNAM",
        "location": "Dong Nai",
        "phone": "(+84) 25-1730-8199",
        "hours": "09:00-22:00",
        "address": "No. 38 Phan Trung Street, Quarter 28, Tam Hiep Ward, Dong Nai City, Vietnam",
    },
]

# Header
st.markdown('<div class="hero-title">STORE</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-sub">KOI Thé · 700+ Stores Worldwide</div>', unsafe_allow_html=True)

# Bộ lọc
col1, col2, col3, col4 = st.columns([1, 1, 1, 1.4])
with col1:
    country = st.selectbox("Country", ["All", "VIETNAM", "SINGAPORE", "JAPAN", "THAILAND"])
with col2:
    location = st.selectbox("Location", ["All", "Ho Chi Minh", "Dong Nai", "Ha Noi", "Da Nang"])
with col3:
    brand = st.selectbox("Brand", ["All", "KOI Thé", "KOI Café"])
with col4:
    keyword = st.text_input("Tìm kiếm tên / địa chỉ", placeholder="Ví dụ: Crescent, Cong Hoa...")

# Xử lý lọc
filtered = [
    s for s in STORES
    if (country == "All" or s["country"] == country)
    and (location == "All" or s["location"] == location)
    and (brand == "All" or s["brand"] == brand)
    and (
        not keyword
        or keyword.lower() in s["name"].lower()
        or keyword.lower() in s["address"].lower()
    )
]

st.divider()
st.caption(f"Hiển thị {len(filtered)} cửa hàng")

# Hiển thị dạng lưới 3 cột
if filtered:
    cols = st.columns(3)
    for i, store in enumerate(filtered):
        with cols[i % 3]:
            st.markdown(
                f"""
                <div class="store-card">
                  <div class="brand-tag">{store['brand']} · {store['location']}</div>
                  <div class="store-name">{store['name']}</div>
                  <div class="store-meta"><strong>Tel:</strong> {store['phone']}</div>
                  <div class="store-meta"><strong>Hours:</strong> {store['hours']}</div>
                  <div class="store-meta">{store['address']}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
else:
    st.info("Không tìm thấy cửa hàng phù hợp.")

st.markdown("---")
st.caption("© 2026 KOI Thé Store Clone (Built with Streamlit)")
