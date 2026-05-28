import streamlit as st
import matplotlib.pyplot as plt
from wordcloud import WordCloud
import pandas as pd
import time
import altair as alt
import os

from src.preprocess import preprocess_pipeline
from src.model import TextClassifier
from src.train import train_and_save_model
# Import dữ liệu mặc định làm backup
from data.mock_data import texts_news, labels_news, texts_spam, labels_spam, texts_cskh, labels_cskh

# --- CẤU HÌNH TRANG ---
st.set_page_config(page_title="Đồ Án NLP | All-in-One", page_icon="⚡", layout="wide")

# --- CSS TÙY CHỈNH ---
st.markdown("""
    <style>
    .main-header { font-size: 2.5rem; font-weight: 700; color: #4CAF50; margin-bottom: 0px;}
    .sub-header { font-size: 1.1rem; color: #888; margin-bottom: 20px;}
    .stTextArea textarea { font-size: 1.1rem !important; border-radius: 10px;}
    .stButton>button { border-radius: 8px; font-weight: bold; font-size: 1.1rem; height: 3rem;}
    .upload-box { border: 2px dashed #4CAF50; padding: 20px; border-radius: 10px; text-align: center;}
    /* Tùy chỉnh màu sắc metric */
    div[data-testid="stMetricValue"] { color: #4CAF50; }
    </style>
""", unsafe_allow_html=True)

# Khởi tạo thư mục models nếu chưa có
os.makedirs("models", exist_ok=True)

@st.cache_resource
def get_classifier():
    return TextClassifier()

classifier = get_classifier()

# --- SIDEBAR ---
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/2103/2103125.png", width=80)
    st.title("🛠️ Module NLP")
    
    che_do = st.radio("Chức năng:", [
        "📰 1. Phân Loại Tin Tức",
        "🛡️ 2. Bộ Lọc Bình Luận (Spam)",
        "🛒 3. CSKH & Phản Hồi",
        "⚙️ 4. Quản Lý & Train Data"
    ], label_visibility="collapsed")

    st.divider()
    st.markdown("👨‍💻 **Sinh viên:** Dương Trường Tài\n\n🎓 **MSSV:** 123001011")

# =========================================================================
# GIAO DIỆN CHỨC NĂNG 1, 2, 3 (DỰ ĐOÁN)
# =========================================================================
if "4. Quản Lý & Train Data" not in che_do:
    if "Tin Tức" in che_do:
        st.markdown('<p class="main-header">📰 Tự Động Phân Loại Chuyên Mục</p>', unsafe_allow_html=True)
        st.markdown('<p class="sub-header">Hệ thống AI nhận diện chủ đề báo chí: Thể thao, Kinh tế, Giải trí, Pháp luật.</p>', unsafe_allow_html=True)
        current_model, current_labels = "model_tintuc.pkl", ["Thể thao", "Kinh tế", "Giải trí", "Pháp luật"]
        placeholder_text = "Nhập nội dung bài báo vào đây (Ví dụ: VN-Index hôm nay chìm trong sắc đỏ...)"

    elif "Spam" in che_do:
        st.markdown('<p class="main-header">🛡️ Hệ Thống Kiểm Duyệt Fanpage</p>', unsafe_allow_html=True)
        st.markdown('<p class="sub-header">Phân loại bình luận An toàn hoặc tự động đánh dấu Rác/Độc hại.</p>', unsafe_allow_html=True)
        current_model, current_labels = "best_spam_classifier.pkl", ["An Toàn", "Spam / Độc Hại"]
        placeholder_text = "Nhập bình luận của khách hàng vào đây (Ví dụ: Click link này để nhận 500k thẻ cào miễn phí!!!)"

    elif "CSKH" in che_do:
        st.markdown('<p class="main-header">🛒 Phân Tích Mức Độ Ưu Tiên</p>', unsafe_allow_html=True)
        st.markdown('<p class="sub-header">Đánh giá cảm xúc để ưu tiên xử lý: Bình thường, Khẩn cấp (Cần rep gấp), Khen ngợi.</p>', unsafe_allow_html=True)
        current_model, current_labels = "model_cskh.pkl", ["Bình thường", "Khẩn cấp", "Khen ngợi"]
        placeholder_text = "Nhập tin nhắn phản hồi của khách hàng (Ví dụ: Shop ơi giao sai hàng cho mình rồi, giải quyết gấp!)..."

    is_model_loaded = classifier.load_model(current_model, current_labels)

    col1, col_space, col2 = st.columns([1, 0.05, 1.2])

    with col1:
        st.subheader("📝 Nhập dữ liệu")
        user_input = st.text_area("Văn bản cần phân tích:", height=220, placeholder=placeholder_text, label_visibility="collapsed")
        predict_button = st.button("🚀 Xử lý ngôn ngữ (NLP)", type="primary", use_container_width=True)

    with col2:
        st.subheader("📊 Kết quả phân tích")
        if predict_button:
            if not user_input.strip():
                st.warning("⚠️ Vui lòng nhập văn bản trước khi phân tích!")
            elif not is_model_loaded:
                st.error(f"⚠️ Thiếu mô hình `{current_model}`. Hãy sang tab **⚙️ 4. Quản Lý & Train Data** để huấn luyện trước!")
            else:
                with st.spinner('Đang phân tách vector từ vựng...'):
                    time.sleep(0.4) 
                    
                    # Gọi pipeline tiền xử lý
                    processed_text = preprocess_pipeline(user_input)
                    
                    # Gọi hàm dự đoán
                    label, probs_dict = classifier.predict(processed_text)
                    
                    # Hiển thị Nhãn nổi bật
                    st.metric(label="🎯 Nhãn dự đoán AI", value=label.upper())
                    
                    # Vẽ biểu đồ Xác suất
                    st.write("**Phân phối xác suất (Confidence Score):**")
                    df_probs = pd.DataFrame(list(probs_dict.items()), columns=['Chủ Đề', 'Xác Suất (%)'])
                    # Sắp xếp để biểu đồ đẹp hơn (Nhãn dự đoán cao nhất ở trên)
                    df_probs = df_probs.sort_values(by='Xác Suất (%)', ascending=False)
                    
                    chart = alt.Chart(df_probs).mark_bar(cornerRadiusEnd=4, height=25).encode(
                        x=alt.X('Xác Suất (%):Q', scale=alt.Scale(domain=[0, 100])),
                        y=alt.Y('Chủ Đề:N', sort=None, title=""), 
                        color=alt.Color('Xác Suất (%):Q', scale=alt.Scale(scheme='greens'), legend=None),
                        tooltip=['Chủ Đề', 'Xác Suất (%)']
                    ).properties(height=180)
                    
                    text = chart.mark_text(align='left', baseline='middle', dx=3).encode(text='Xác Suất (%):Q')
                    st.altair_chart(chart + text, use_container_width=True)

                    # Vẽ Word Cloud
                    with st.expander("☁️ Trực quan hóa Word Cloud & Tiền xử lý"):
                        st.caption(f"**Văn bản sau khi làm sạch & tách từ:** {processed_text}")
                        try:
                            bg_color = "black" if st.get_option("theme.base") == "dark" else "white"
                            wordcloud = WordCloud(width=600, height=250, background_color=bg_color, colormap='Greens').generate(processed_text)
                            fig2, ax2 = plt.subplots(figsize=(6, 2.5), facecolor=bg_color)
                            ax2.imshow(wordcloud, interpolation='bilinear')
                            ax2.axis("off")
                            st.pyplot(fig2)
                        except ValueError:
                            st.caption("Văn bản quá ngắn để hiển thị Word Cloud.")
        else:
            st.info("👈 Sẵn sàng nhận dữ liệu đầu vào. Hãy nhập câu cần phân tích rồi bấm nút!")

# =========================================================================
# GIAO DIỆN CHỨC NĂNG 4 (HUẤN LUYỆN DỮ LIỆU)
# =========================================================================
else:
    st.markdown('<p class="main-header">⚙️ Quản Lý Dữ Liệu & Huấn Luyện AI</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Cập nhật kiến thức cho mô hình từ file CSV hoặc sử dụng dữ liệu mặc định hệ thống.</p>', unsafe_allow_html=True)
    
    # Từ điển mapping dữ liệu backup
    backup_data_map = {
        "Tin tức (model_tintuc.pkl)": (texts_news, labels_news, "model_tintuc.pkl"),
        "Spam/Toxic (best_spam_classifier.pkl)": (texts_spam, labels_spam, "best_spam_classifier.pkl"),
        "CSKH (model_cskh.pkl)": (texts_cskh, labels_cskh, "model_cskh.pkl")
    }

    col_train1, col_train2 = st.columns([1, 1])
    
    with col_train1:
        st.subheader("1. Chọn mô hình cần huấn luyện")
        target_model = st.selectbox("Mô hình đích:", list(backup_data_map.keys()), label_visibility="collapsed")
        
        st.write("---")
        st.subheader("2. Tải lên dữ liệu (Tùy chọn)")
        with st.expander("Hướng dẫn định dạng file CSV"):
            st.write("File CSV cần có **2 cột** với tiêu đề (header) như sau:")
            st.markdown("- Cột chứa văn bản (Ví dụ: `Text`, `text`, `Nội dung`).\n- Cột chứa nhãn (Ví dụ: `Label`, `label`, `Nhãn`). Nhãn phải là số nguyên (0, 1, 2...).")
            st.warning("Lưu ý: Nếu bạn không tải file lên, hệ thống sẽ tự động dùng dữ liệu chuẩn có sẵn trong code để huấn luyện.")
            
        uploaded_file = st.file_uploader("Kéo thả hoặc tải lên file .CSV của bạn:", type=["csv"])
    
    with col_train2:
        st.subheader("Bản xem trước dữ liệu")
        df_valid = False 
        texts_to_train = []
        labels_to_train = []
        filename_to_save = backup_data_map[target_model][2]
        data_source = ""
        
        if uploaded_file is not None:
            try:
                # --- NÂNG CẤP XỬ LÝ LỖI FONT (Bảo vệ code khỏi lỗi bảng mã) ---
                try:
                    df = pd.read_csv(uploaded_file, encoding='utf-8')
                except UnicodeDecodeError:
                    uploaded_file.seek(0)
                    try:
                        df = pd.read_csv(uploaded_file, encoding='utf-8-sig') 
                    except UnicodeDecodeError:
                        uploaded_file.seek(0)
                        df = pd.read_csv(uploaded_file, encoding='cp1258') 
                
                st.success(f"Tải file '{uploaded_file.name}' thành công!")
                st.dataframe(df.head(5), use_container_width=True)
                
                # Logic Xử lý Tên Cột Thông minh
                df.columns = [str(col).strip().lower() for col in df.columns]
                
                text_col = None
                for col in ['text', 'nội dung', 'content']:
                    if col in df.columns:
                        text_col = col
                        break
                        
                label_col = None
                for col in ['label', 'nhãn', 'category']:
                    if col in df.columns:
                        label_col = col
                        break
                
                if text_col is None:
                    st.error("❌ Không tìm thấy cột chứa nội dung văn bản. Vui lòng đổi tên cột văn bản trong file CSV thành 'text' hoặc 'nội dung'.")
                elif label_col is None:
                    st.error("❌ Không tìm thấy cột chứa nhãn. Máy tính cần biết câu nào thuộc nhãn số mấy để học. Vui lòng thêm cột 'label' vào file CSV.")
                else:
                    try:
                        texts_to_train = df[text_col].astype(str).tolist()
                        if df[label_col].isnull().any():
                            st.warning("⚠️ Cột nhãn có dòng bị trống. Hệ thống sẽ tự động loại bỏ các dòng này.")
                            df = df.dropna(subset=[label_col])
                            texts_to_train = df[text_col].astype(str).tolist()
                            
                        labels_to_train = df[label_col].astype(int).tolist()
                        data_source = "File CSV tải lên"
                        df_valid = True
                        st.success("✅ File CSV hợp lệ, sẵn sàng huấn luyện!")
                    except ValueError:
                        st.error("❌ Lỗi dữ liệu: Cột Nhãn (Label) phải chứa các CHỮ SỐ (0, 1, 2...). Hãy kiểm tra lại file CSV của bạn.")
            except Exception as e:
                st.error(f"Lỗi đọc file CSV không xác định: {e}")
        else:
            st.info("Chưa có file CSV được tải lên. Dữ liệu dự phòng mặc định (từ file `data/mock_data.py`) sẽ được sử dụng.")
            texts_to_train, labels_to_train, _ = backup_data_map[target_model]
            data_source = "Dữ liệu dự phòng mặc định"
            df_valid = True 
            
    st.divider()
    
    # Nút bấm Train 
    if st.button("🧠 Bắt Đầu Huấn Luyện (Start Training)", type="primary", use_container_width=True, disabled=not df_valid):
        with st.status(f"Đang tiến hành huấn luyện từ {data_source}...", expanded=True) as status:
            st.write(f"Đang phân tích **{len(texts_to_train)}** mẫu dữ liệu...")
            st.write("1. Làm sạch và tách từ tiếng Việt (Word Tokenization)...")
            time.sleep(1) 
            
            st.write("2. Vector hóa ngữ nghĩa bằng TF-IDF...")
            time.sleep(1)
            
            st.write("3. Huấn luyện bằng thuật toán Logistic Regression...")
            is_success, msg = train_and_save_model(texts_to_train, labels_to_train, filename_to_save)
            
            if is_success:
                status.update(label=f"Hoàn tất huấn luyện: {filename_to_save}", state="complete", expanded=False)
                st.success("🎉 " + msg)
                st.info("💡 Bạn có thể quay lại các Tab chức năng để kiểm tra độ thông minh mới của AI!")
                st.cache_resource.clear()
            else:
                status.update(label="Huấn luyện thất bại", state="error", expanded=True)
                st.error("❌ " + msg)