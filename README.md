# Đại Học Lạc Hồng — Bài Cuối Môn Xử Lý Ngôn Ngữ Tự Nhiên (NLP)

## Thông tin sinh viên
| STT | Mã Số Sinh Viên | Họ và Tên |
| :--- | :--- | :--- |
| 1 | 123001011 | Dương Trường Tài |

* **Đề tài đã chọn:** Đề tài 5 — Phân loại văn bản (Text Classification)

---

## 1. Tổng quan dự án (Project Overview)
Dự án này xây dựng một hệ thống **All-in-One Text Classification Dashboard** dựa trên giao diện Web tương tác (Streamlit). Hệ thống không chỉ giải quyết một bài toán đơn lẻ mà mở rộng ra 3 luồng ứng dụng thực tế trong doanh nghiệp:
* **📰 Phân loại Tin tức Báo chí:** Nhận diện 4 chủ đề cốt lõi (Thể thao, Kinh tế, Giải trí, Pháp luật).
* **🛡️ Kiểm duyệt Mạng xã hội:** Nhận diện và tự động đánh dấu bình luận Rác/Độc hại (Spam/Toxic) trên Fanpage (2 nhãn).
* **🛒 Chăm sóc Khách hàng (CSKH):** Phân tích phản hồi khách hàng để ưu tiên xử lý (3 nhãn: Bình thường, Khẩn cấp, Khen ngợi).

Đặc biệt, dự án tích hợp module **Dynamic Training (Huấn luyện động)**, cho phép người dùng cuối tự động tải file `.csv` lên để huấn luyện lại mô hình mà không cần can thiệp vào mã nguồn.

---

## 2. Phương pháp Học máy (Machine Learning Methodology)
Hệ thống sử dụng **Pipeline** kết hợp giữa các kỹ thuật NLP truyền thống và mô hình phân loại thống kê:
1. **Tiền xử lý ngôn ngữ (Text Preprocessing):** * Làm sạch văn bản, loại bỏ dấu câu, chuyển chữ thường.
   * Cắt từ tiếng Việt (Word Tokenization) để giữ lại ngữ nghĩa của từ ghép.
2. **Trích xuất đặc trưng (Feature Extraction):** * Sử dụng `TfidfVectorizer` (Term Frequency-Inverse Document Frequency) với cấu hình `ngram_range=(1, 2)` để bắt được các cụm 2 từ (Bigram) quan trọng. Cắt giảm chiều dữ liệu xuống tối đa `max_features=5000` để tối ưu hóa tốc độ.
3. **Mô hình Phân loại (Classifier):** * Sử dụng thuật toán `LogisticRegression` kết hợp `class_weight='balanced'`. Thuật toán này được tinh tuyển nhờ khả năng tính toán xác suất (Softmax/Confidence Score) phân phối cực kỳ chuẩn xác, giúp biểu đồ trực quan hoạt động trơn tru với các bài toán đa lớp (Multi-class).

---

## 3. Kiến trúc Mã nguồn (Project Structure)
Dự án được tái cấu trúc theo tiêu chuẩn phần mềm (Software Engineering) với các module được chia tách rõ ràng:

```text
123001011_baiCuoiKiNLP/
│
├── app.py                      # ★ Entry point: Giao diện Web Streamlit (Dashboard)
├── requirements.txt            # Danh sách thư viện phụ thuộc (Dependencies)
├── README.md                   # Tài liệu mô tả dự án
│
├── src/                        # Module Pipeline cốt lõi
│   ├── __init__.py
│   ├── preprocess.py           # Logic tiền xử lý, chuẩn hoá văn bản
│   ├── model.py                # Class TextClassifier (Tải mô hình & Dự đoán)
│   └── train.py                # Hàm huấn luyện Pipeline và lưu mô hình (.pkl)
│
├── data/                       # Quản lý tập dữ liệu
│   ├── __init__.py
│   └── mock_data.py            # Dữ liệu chuẩn được gán nhãn sẵn dùng làm backup
│
├── scripts/                    # Script tiện ích chạy độc lập
│   └── evaluate_model.py       # Tính toán Metrics (Accuracy, Precision, Recall, F1)
│
└── models/                     # Thư mục lưu trữ trọng số mô hình (Tự động sinh ra)
    ├── model_tintuc.pkl
    ├── best_spam_classifier.pkl
    └── model_cskh.pkl
4. Hướng dẫn Cài đặt và Vận hành
4.1. Cài đặt môi trường
Đảm bảo máy tính đã cài đặt Python 3.8+. Mở Terminal tại thư mục gốc và chạy:

Bash
pip install -r requirements.txt
4.2. Khởi tạo Mô hình lần đầu (Training)
Trước khi khởi chạy Web, hệ thống cần được huấn luyện để sinh ra các file .pkl. Bạn có thể thực hiện bằng 1 trong 2 cách:

Cách 1 (Dùng Terminal): Chạy lệnh python src/train.py.

Cách 2 (Dùng Giao diện Web): Chạy app.py, vào Tab "Quản Lý & Train Data", chọn từng chức năng và bấm "Bắt Đầu Huấn Luyện".

4.3. Khởi chạy Dashboard
Khởi động giao diện người dùng bằng lệnh:

Bash
streamlit run app.py
Trình duyệt sẽ tự động mở tại địa chỉ: http://localhost:8501.

5. Đánh giá Mô hình (Model Evaluation)
Để kiểm tra độ hiệu quả của mô hình trên tập dữ liệu hiện tại, sinh viên đã xây dựng script đánh giá độc lập. Chạy lệnh sau trong Terminal:

Bash
python scripts/evaluate_model.py
Hệ thống sẽ in ra màn hình Classification Report chi tiết bao gồm các chỉ số Accuracy, Precision, Recall, và F1-score cho từng nhãn của cả 3 bài toán.

6. Tính năng Nổi bật (Key Features)
⚡ Xử lý linh hoạt ngoại lệ (Error Handling): Hệ thống tự động chống lỗi bộ mã (Encoding - utf-8, cp1258) và tự động nhận diện tên cột đa dạng khi người dùng tải file CSV lên.

📊 Trực quan hóa Dữ liệu (Visualization): Tích hợp biểu đồ phân phối xác suất sử dụng thư viện Altair và WordCloud giúp giải thích quyết định của AI một cách minh bạch.

🛡️ Quản lý Cache thông minh: Sử dụng @st.cache_resource để tải mô hình 1 lần duy nhất, tăng tốc độ xử lý câu lệnh dưới 1 giây.