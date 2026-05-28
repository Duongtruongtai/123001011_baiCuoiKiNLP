import os
import pickle
import sys

# Đảm bảo đường dẫn import luôn đúng
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.preprocess import preprocess_pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

def train_and_save_model(texts, labels, filename):
    """
    Hàm huấn luyện mô hình.
    Có thể gọi từ file khác (app.py) hoặc chạy trực tiếp.
    """
    try:
        texts_cleaned = [preprocess_pipeline(text) for text in texts]
        
        # Sử dụng Logistic Regression để lấy xác suất chuẩn 100%
        pipeline = Pipeline([
            ("tfidf", TfidfVectorizer(ngram_range=(1, 2), max_features=5000, sublinear_tf=True)),
            ("clf", LogisticRegression(max_iter=1000, C=1.0, class_weight='balanced'))
        ])
        
        pipeline.fit(texts_cleaned, labels)
        
        os.makedirs("models", exist_ok=True)
        save_path = os.path.join("models", filename)
        with open(save_path, 'wb') as f:
            pickle.dump(pipeline, f)
            
        return True, f"Huấn luyện và lưu [{filename}] thành công!"
    except Exception as e:
        return False, f"Lỗi trong quá trình huấn luyện: {str(e)}"

# --- ĐOẠN CODE NÀY ĐƯỢC THÊM VÀO ĐỂ BẠN CÓ THỂ CHẠY TRỰC TIẾP ---
if __name__ == "__main__":
    from data.mock_data import texts_news, labels_news, texts_spam, labels_spam, texts_cskh, labels_cskh
    
    print("Bắt đầu huấn luyện tự động 3 mô hình từ dữ liệu mặc định...\n")
    
    # Train 1: Tin tức
    success, msg = train_and_save_model(texts_news, labels_news, "model_tintuc.pkl")
    print(msg)
    
    # Train 2: Fanpage Spam
    success, msg = train_and_save_model(texts_spam, labels_spam, "best_spam_classifier.pkl")
    print(msg)
    
    # Train 3: CSKH
    success, msg = train_and_save_model(texts_cskh, labels_cskh, "model_cskh.pkl")
    print(msg)
    
    print("\nHOÀN TẤT! Bạn có thể mở giao diện Web ngay bây giờ.")