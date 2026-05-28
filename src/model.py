import pickle
import os

class TextClassifier:
    def __init__(self, model_dir="models"):
        self.model_dir = model_dir
        self.pipeline = None
        self.labels = []

    def load_model(self, model_name, labels):
        self.labels = labels
        mod_path = os.path.join(self.model_dir, model_name)
        
        if os.path.exists(mod_path):
            with open(mod_path, 'rb') as f:
                self.pipeline = pickle.load(f)
            return True
        return False

    def predict(self, processed_text):
        if self.pipeline is None:
            return "Lỗi Mô Hình", {label: 0 for label in self.labels}
        
        # 1. Trích xuất dự đoán nhãn chính
        pred_idx = self.pipeline.predict([processed_text])[0]
        prediction = self.labels[pred_idx]
        
        # 2. Rút xuất trực tiếp xác suất chuẩn từ Logistic Regression
        probs = self.pipeline.predict_proba([processed_text])[0]
        prob_dict = {label: round(prob * 100, 2) for label, prob in zip(self.labels, probs)}
                
        return prediction, prob_dict