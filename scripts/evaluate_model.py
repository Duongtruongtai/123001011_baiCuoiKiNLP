# scripts/evaluate_model.py
import os
import sys
import pickle
from sklearn.metrics import classification_report, accuracy_score

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from data.mock_data import texts_news, labels_news, texts_spam, labels_spam, texts_cskh, labels_cskh
from src.preprocess import preprocess_pipeline

def evaluate(model_filename, texts, true_labels, target_names):
    print(f"\n{'='*50}")
    print(f"ĐÁNH GIÁ MÔ HÌNH: {model_filename}")
    print(f"{'='*50}")
    
    mod_path = os.path.join("models", model_filename)
    if not os.path.exists(mod_path):
        print(f"Không tìm thấy mô hình {mod_path}")
        return

    with open(mod_path, 'rb') as f:
        pipeline = pickle.load(f)
        
    texts_cleaned = [preprocess_pipeline(text) for text in texts]
    predictions = pipeline.predict(texts_cleaned)
    
    acc = accuracy_score(true_labels, predictions)
    print(f"Độ chính xác tổng thể (Accuracy): {acc:.2%}\n")
    print("Báo cáo chi tiết (Classification Report):")
    print(classification_report(true_labels, predictions, target_names=target_names))

if __name__ == "__main__":
    evaluate("model_tintuc.pkl", texts_news, labels_news, ["Thể thao", "Kinh tế", "Giải trí", "Pháp luật"])
    evaluate("best_spam_classifier.pkl", texts_spam, labels_spam, ["An Toàn", "Spam / Độc Hại"])
    evaluate("model_cskh.pkl", texts_cskh, labels_cskh, ["Bình thường", "Khẩn cấp", "Khen ngợi"])