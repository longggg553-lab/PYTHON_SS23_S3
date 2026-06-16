# PHÂN TÍCH GIẢI PHÁP

# 1. Cấu trúc thư mục dự án

# rikkei_aviation/
# │
# ├── main.py
# │
# ├── core/
# │   ├── __init__.py
# │   ├── logistics.py
# │   └── manager.py
# │
# ├── utils/
# │   ├── __init__.py
# │   ├── time_helper.py
# │   └── file_helper.py
# │
# └── aviation_logs/

# 2. Tại sao không nên dùng from math import *

# Câu lệnh "from math import *" sẽ import toàn bộ hàm, biến và hằng số của thư viện math vào chương trình. Điều này làm ô nhiễm namespace, dễ gây xung đột tên với các biến hoặc hàm do lập trình viên tự tạo.

# Ví dụ:

# from math import *

# pi = "Rikkei"

# Lúc này rất dễ gây nhầm lẫn với hằng số pi của thư viện math.

# Ngoài ra khi đọc code sẽ khó biết hàm nào đến từ thư viện nào.

# Nên sử dụng:

# import math

# hoặc

# from math import ceil

# để chương trình rõ ràng, dễ bảo trì và tránh lỗi xung đột tên.