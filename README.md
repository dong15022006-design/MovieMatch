# 🎬 MovieMatch - Hệ Thống Gợi Ý Phim

**MovieMatch** là một ứng dụng web gợi ý phim thông minh, được xây dựng dựa trên bộ dữ liệu MovieLens Latest Small. Hệ thống sử dụng thuật toán **Item-Item Collaborative Filtering** (Lọc cộng tác dựa trên vật phẩm) với Adjusted Cosine và Significance Weighting để đưa ra những gợi ý phim có độ tương đồng cao nhất.

## ✨ Tính năng chính
- **Tìm kiếm phim:** Tìm kiếm phim theo tên (hỗ trợ tìm kiếm tương đối).
- **Gợi ý thông minh:** Hiển thị top 20 bộ phim tương tự với bộ phim đang xem, kèm theo điểm số tương đồng (Similarity Score).
- **Hệ thống tài khoản:** Đăng ký (yêu cầu Gmail), Đăng nhập, Đăng xuất bảo mật (mật khẩu được mã hóa Bcrypt).
- **Khôi phục mật khẩu:** Chức năng quên mật khẩu gửi link khôi phục qua Gmail.
- **Bảo mật:** Bắt buộc đăng nhập mới có thể truy cập vào hệ thống gợi ý phim.
- **Giao diện:** Thiết kế hiện đại theo phong cách Dark Neumorphism (Tân mềm tối) cho trang Đăng nhập/Đăng ký, giao diện sáng cho trang chủ.

## 🛠 Công nghệ sử dụng
- **Backend:** Python, FastAPI, Uvicorn
- **Cơ sở dữ liệu:** PostgreSQL (giao tiếp qua SQLAlchemy)
- **Frontend:** HTML, CSS, Jinja2 Templates
- **Xử lý dữ liệu (Offline):** Pandas, Numpy, SciPy, Scikit-learn
- **Bảo mật:** Passlib (Bcrypt), Starlette Session Middleware

## 📂 Cấu trúc thư mục
```text
MovieMatch_DA4/
├── app/                  # Chứa mã nguồn chính của ứng dụng FastAPI
│   ├── templates/        # Các file giao diện HTML (Jinja2)
│   ├── static/           # File tĩnh (CSS)
│   ├── database.py       # Kết nối Database
│   ├── models.py         # Định nghĩa bảng CSDL
│   ├── queries.py        # Các câu lệnh SQL
│   └── main.py           # File chạy chính, chứa các Route
├── data/                 # Chứa dữ liệu (CSV, và thư mục ml-latest-small)
├── scripts/              # Chứa các script chạy ngoại tuyến
│   ├── build_recommendations.py # Script huấn luyện AI, tạo file CSV
│   ├── load_to_postgres.py      # Script nạp dữ liệu vào Database
│   └── schema.sql               # File tạo bảng CSDL
├── tests/                # Chứa các file test
├── .env                  # Biến môi trường (Cần tự tạo)
├── requirements.txt      # Thư viện cần thiết để chạy Web
├── requirements-train.txt# Thư viện cần thiết để chạy AI
└── README.md             # File giới thiệu này