import re
from underthesea import word_tokenize

def clean_text(text):
    """
    Hàm làm sạch văn bản cơ bản:
    1. Chuyển thành chữ thường
    2. Loại bỏ các ký tự đặc biệt, số, dấu câu
    3. Loại bỏ khoảng trắng thừa
    """
    if not isinstance(text, str):
        return ""
    
    # Chuyển về chữ thường
    text = text.lower()
    
    # Giữ lại các chữ cái tiếng Việt và khoảng trắng, loại bỏ các ký tự khác (bao gồm số và dấu)
    text = re.sub(r'[^a-zàáạảãâầấậẩẫăằắặẳẵèéẹẻẽêềếệểễìíịỉĩòóọỏõôồốộổỗơờớợởỡùúụủũưừứựửữỳýỵỷỹđ\s]', ' ', text)
    
    # Loại bỏ khoảng trắng thừa
    text = re.sub(r'\s+', ' ', text).strip()
    
    return text

def tokenize_vietnamese(text):
    """
    Hàm tách từ tiếng Việt sử dụng thư viện underthesea.
    Ví dụ: "Học sinh học sinh học" -> "Học_sinh học sinh_học"
    """
    # format="text" sẽ trả về string với các từ ghép được nối bằng dấu gạch dưới "_"
    tokenized_text = word_tokenize(text, format="text")
    return tokenized_text

def preprocess_pipeline(text):
    """
    Pipeline hoàn chỉnh để tiền xử lý 1 đoạn văn bản
    """
    # Bước 1: Làm sạch
    cleaned = clean_text(text)
    
    # Bước 2: Tách từ
    tokenized = tokenize_vietnamese(cleaned)
    
    return tokenized

# --- Phần Test Code ---
# Chạy thử nếu file này được gọi trực tiếp
if __name__ == "__main__":
    sample = "   AI (Trí tuệ nhân tạo) đang thay đổi hoàn toàn cục diện thế giới công nghệ năm 2026!!!   "
    print("Văn bản gốc:", sample)
    print("Sau khi làm sạch:", clean_text(sample))
    print("Sau khi tách từ:", preprocess_pipeline(sample))