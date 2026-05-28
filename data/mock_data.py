# data.py

# --- 1. DỮ LIỆU TIN TỨC (4 Nhãn: 0-Thể thao, 1-Kinh tế, 2-Giải trí, 3-Pháp luật) ---
texts_news = [
    "Đội tuyển Việt Nam lội ngược dòng ngoạn mục phút 90.",
    "Huấn luyện viên Park Hang Seo chia tay đội tuyển.",
    "Thị trường chứng khoán hôm nay chìm trong sắc đỏ, VN-Index giảm sâu.",
    "Giá vàng SJC tăng kỷ lục vượt mốc 80 triệu đồng/lượng.",
    "Trấn Thành ra mắt phim điện ảnh mới vào dịp Tết.",
    "Hoa hậu Thùy Tiên trình diễn catwalk ấn tượng tại sự kiện.",
    "Khởi tố vụ án lừa đảo chiếm đoạt tài sản qua mạng.",
    "Bắt quả tang nhóm đối tượng tổ chức đánh bạc quy mô lớn."
]
labels_news = [0, 0, 1, 1, 2, 2, 3, 3]

# --- 2. DỮ LIỆU SPAM FANPAGE (2 Nhãn: 0-An toàn, 1-Spam/Độc hại) ---
texts_spam = [
    "Quán bán bún ngon quá, cho mình xin địa chỉ nhé.",
    "Shop tư vấn nhiệt tình, gấu mềm mịn lắm.",
    "Hôm nay tôi buồn quá, chỉ muốn ăn một tô bún.",
    "Chào shop, chúc shop buôn may bán đắt.",
    "Ai muốn kiếm 500k một ngày chỉ bằng việc bấm điện thoại thì inbox mình nha!!!",
    "Click vào link này để nhận ngay thẻ cào 100k miễn phí: http://bit.ly/nhantien",
    "Tuyển CTV đăng bài bán quần áo, thu nhập 5-10tr/tháng.",
    "Quán nấu dở ẹc, thái độ phục vụ kém, tẩy chay."
]
labels_spam = [0, 0, 0, 0, 1, 1, 1, 1]

# --- 3. DỮ LIỆU CHĂM SÓC KHÁCH HÀNG (3 Nhãn: 0-Bình thường, 1-Khẩn cấp, 2-Khen ngợi) ---
texts_cskh = [
    "Shop ơi, cho mình hỏi sản phẩm này có size M không?",
    "Mình muốn đổi địa chỉ giao hàng, mã đơn là 12345.",
    "Gấp gấp! Shop ơi mình nhận sai hàng rồi, mình đặt màu đỏ sao giao màu đen, xử lý ngay giúp mình!",
    "Bên vận chuyển làm rách bao bì, hàng bên trong bị hỏng hết rồi, mình cần hoàn tiền gấp!",
    "Đóng gói siêu cẩn thận, mở ra thơm phức, cho shop 5 sao nhé.",
    "Chất lượng sản phẩm tuyệt vời, sẽ ủng hộ shop dài dài."
]
labels_cskh = [0, 0, 1, 1, 2, 2]