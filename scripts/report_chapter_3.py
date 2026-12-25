# -*- coding: utf-8 -*-
"""Chapter 3: System Analysis & Design (Requirements, Use Cases, Diagrams, 12-Table Database Spec, UI/UX)."""


def get_chapter_3():
    blocks = []

    blocks.append({"type": "chapter", "title": "CHƯƠNG 3: PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG"})

    # 3.1 Functional Requirements
    blocks.append({"type": "h2", "text": "3.1. Phân tích yêu cầu chức năng"})
    blocks.append({"type": "p", "text": (
        "Dựa trên kết quả khảo sát hiện trạng ở Chương 1, "
        "hệ thống Quản lý Khách sạn và Homestay LuxStay phục vụ 4 nhóm tác nhân (Actors) với phạm vi chức năng "
        "phân quyền rõ ràng: Khách vãng lai (Guest), Khách hàng đã đăng ký (Customer), Lễ tân / Chủ cơ sở "
        "(Staff/Host) và Quản trị viên hệ thống (Admin). Bảng 3.1 tổng hợp đầy đủ 24 yêu cầu chức năng cốt lõi "
        "của hệ thống."
    )})
    blocks.append({"type": "table", "caption": "Bảng 3.1: Danh mục yêu cầu chức năng hệ thống LuxStay (FR-01 đến FR-24)",
                   "headers": ["Mã YC", "Nhóm chức năng", "Tác nhân", "Mô tả chi tiết yêu cầu chức năng"],
                   "rows": [
                       ["FR-01", "Khám phá & Tìm kiếm", "Khách vãng lai", "Xem trang chủ với Hero Slider, danh sách 30+ Homestay/Khách sạn nổi bật theo 3 miền Bắc – Trung – Nam."],
                       ["FR-02", "Khám phá & Tìm kiếm", "Khách vãng lai", "Tìm kiếm phòng trống theo ngày nhận – ngày trả, khu vực, số lượng khách và loại hình cơ sở."],
                       ["FR-03", "Khám phá & Tìm kiếm", "Khách vãng lai", "Lọc nâng cao theo khoảng giá/đêm, điểm đánh giá sao và danh sách tiện nghi (hồ bơi vô cực, spa, bãi biển riêng, bếp riêng)."],
                       ["FR-04", "Khám phá & Tìm kiếm", "Khách vãng lai", "Xem chi tiết cơ sở lưu trú: mô tả, thư viện ảnh, danh sách hạng phòng, tiện nghi đi kèm và nhận xét thực tế."],
                       ["FR-05", "Tài khoản & Xác thực", "Khách vãng lai", "Đăng ký tài khoản khách hàng mới (kiểm tra trùng Email, định dạng SĐT, độ mạnh mật khẩu)."],
                       ["FR-06", "Tài khoản & Xác thực", "Tất cả", "Đăng nhập, đăng xuất, đổi mật khẩu và cập nhật hồ sơ cá nhân (họ tên, số điện thoại, số CCCD)."],
                       ["FR-07", "Đặt phòng trực tuyến", "Khách hàng", "Chọn phòng/căn homestay, chọn ngày Check-in/Check-out, kiểm tra tình trạng trống tức thời và tạo đơn đặt phòng."],
                       ["FR-08", "Đặt phòng trực tuyến", "Khách hàng", "Chọn dịch vụ bổ sung ngay khi đặt phòng (đưa đón sân bay, ăn sáng buffet, spa, trang trí tiệc)."],
                       ["FR-09", "Đặt phòng trực tuyến", "Khách hàng", "Nhập và kiểm tra tính hợp lệ của mã khuyến mãi (Voucher) để tự động khấu trừ vào tổng tiền."],
                       ["FR-10", "Đặt phòng trực tuyến", "Khách hàng", "Xem lịch sử đặt phòng cá nhân, tra cứu mã đặt phòng (BookingCode) và hóa đơn điện tử chi tiết."],
                       ["FR-11", "Đặt phòng trực tuyến", "Khách hàng", "Gửi yêu cầu hủy đặt phòng trước thời hạn theo chính sách hủy và theo dõi trạng thái hoàn tiền."],
                       ["FR-12", "Đánh giá & Phản hồi", "Khách hàng", "Gửi đánh giá điểm (thang 1–10) và nhận xét chỉ sau khi đã hoàn tất lưu trú (CheckedOut/Completed)."],
                       ["FR-13", "Vận hành Lễ tân", "Lễ tân / Chủ cơ sở", "Xem sơ đồ phòng trực quan (Room Rack) theo trạng thái: Sẵn sàng, Đã giữ chỗ, Đang ở, Đang dọn, Bảo trì."],
                       ["FR-14", "Vận hành Lễ tân", "Lễ tân / Chủ cơ sở", "Tiếp nhận, kiểm tra đặt cọc và phê duyệt đơn đặt phòng (chuyển từ Pending sang Confirmed)."],
                       ["FR-15", "Vận hành Lễ tân", "Lễ tân / Chủ cơ sở", "Thực hiện thủ tục nhận phòng (Check-in): xác nhận CCCD, giao phòng, chuyển phòng sang Occupied."],
                       ["FR-16", "Vận hành Lễ tân", "Lễ tân / Chủ cơ sở", "Ghi nhận thêm dịch vụ phát sinh trong quá trình khách lưu trú (minibar, giặt ủi, thuê xe, phụ thu)."],
                       ["FR-17", "Vận hành Lễ tân", "Lễ tân / Chủ cơ sở", "Thực hiện trả phòng (Check-out): chốt hóa đơn tổng hợp, xác nhận thanh toán và chuyển phòng sang Cleaning."],
                       ["FR-18", "Vận hành Lễ tân", "Lễ tân / Chủ cơ sở", "Cập nhật trạng thái dọn phòng hoàn tất (Cleaning → Available) hoặc khóa phòng bảo trì (Maintenance)."],
                       ["FR-19", "Quản trị Danh mục", "Quản trị viên", "Thêm, sửa, ẩn/hiện thông tin Khu vực (Regions), Cơ sở lưu trú (Homestays) và Tiện nghi (Amenities)."],
                       ["FR-20", "Quản trị Danh mục", "Quản trị viên", "Quản lý Hạng phòng (RoomTypes), danh sách Số phòng (Rooms) và cấu hình giá cơ bản/cuối tuần."],
                       ["FR-21", "Quản trị Danh mục", "Quản trị viên", "Quản lý danh mục Dịch vụ bổ sung (Services) và chương trình Khuyến mãi / Voucher (Promotions)."],
                       ["FR-22", "Quản trị Hệ thống", "Quản trị viên", "Quản lý tài khoản người dùng, khóa/mở khóa tài khoản và gán vai trò phân quyền (Admin/Staff/Customer)."],
                       ["FR-23", "Quản trị Nội dung", "Quản trị viên", "Kiểm duyệt bình luận/đánh giá vi phạm tiêu chuẩn cộng đồng và tính lại điểm trung bình cơ sở."],
                       ["FR-24", "Báo cáo & Thống kê", "Quản trị viên", "Xem Dashboard tổng hợp doanh thu theo tháng/khu vực, tỷ lệ lấp đầy phòng (Occupancy) và xuất báo cáo."]
                   ]})

    # 3.2 Non-Functional Requirements
    blocks.append({"type": "h2", "text": "3.2. Phân tích yêu cầu phi chức năng"})
    blocks.append({"type": "p", "text": (
        "Bên cạnh các chức năng nghiệp vụ, chất lượng vận hành thực tế của hệ thống LuxStay được đo lường thông "
        "qua 10 yêu cầu phi chức năng (Non-Functional Requirements) định lượng trong Bảng 3.2."
    )})
    blocks.append({"type": "table", "caption": "Bảng 3.2: Đặc tả yêu cầu phi chức năng (NFR-01 đến NFR-10)",
                   "headers": ["Mã YC", "Nhóm chất lượng", "Tiêu chí kỹ thuật và ngưỡng định lượng mục tiêu"],
                   "rows": [
                       ["NFR-01", "Hiệu năng phản hồi", "Thời gian tải trang danh sách/tìm kiếm < 300ms với 95% yêu cầu ở mức tải 200 CCU; truy vấn đọc sử dụng AsNoTracking()."],
                       ["NFR-02", "Tính nhất quán giao dịch", "Đảm bảo 0% xảy ra trùng lịch đặt phòng (Overbooking) khi nhiều khách đặt đồng thời cùng một phòng nhờ mức cô lập Serializable."],
                       ["NFR-03", "Bảo mật xác thực", "Mật khẩu băm bằng PBKDF2-HMAC-SHA256 kèm salt; Cookie xác thực cấu hình HttpOnly, Secure, SameSite=Lax."],
                       ["NFR-04", "Phòng chống tấn công Web", "Chống SQL Injection (EF Core Parameterized Queries), XSS (Razor Auto-Encoding) và CSRF (ValidateAntiForgeryToken)."],
                       ["NFR-05", "Khả năng mở rộng", "Kiến trúc tách biệt Core.Database và homestayweb; dễ dàng bổ sung dự án Web API hoặc Mobile App dùng chung tầng dữ liệu."],
                       ["NFR-06", "Độ sẵn sàng & Khôi phục", "Cơ sở dữ liệu SQL Server hỗ trợ sao lưu định kỳ hàng ngày; xử lý ngoại lệ toàn cục không làm lộ Stack Trace ra trình duyệt."],
                       ["NFR-07", "Tính tương thích trình duyệt", "Hiển thị chuẩn trên Chrome, Edge, Firefox, Safari mới nhất; tương thích tốt cả Desktop (≥1200px), Tablet và Mobile (≥360px)."],
                       ["NFR-08", "Khả năng bảo trì", "Tuân thủ chuẩn mã nguồn C#/.NET 8, tách biệt Interface/Implementation qua DI, dễ dàng viết Unit Test tự động."],
                       ["NFR-09", "Trải nghiệm người dùng", "Ngôn ngữ tiếng Việt nhất quán, thông báo lỗi xác thực rõ ràng ngay cạnh trường nhập liệu, thời gian đặt phòng ≤ 3 bước."],
                       ["NFR-10", "Ghi nhật ký vận hành", "Ghi nhận log chuẩn hóa (ILogger) cho các thao tác tạo đơn, hủy đơn, thay đổi trạng thái phòng và ngoại lệ hệ thống."]
                   ]})

    # 3.3 Use Case Modeling
    blocks.append({"type": "h2", "text": "3.3. Mô hình hóa chức năng bằng sơ đồ Use Case"})
    blocks.append({"type": "p", "text": (
        "Sơ đồ Use Case tổng quát (Hình 3.1) mô tả bức tranh toàn cảnh tương tác giữa 4 tác nhân với 14 nhóm "
        "Use Case chính của hệ thống LuxStay. Tác nhân Khách hàng (Customer) kế thừa toàn bộ quyền xem và tìm kiếm "
        "của Khách vãng lai (Guest), đồng thời mở rộng các quyền tương tác giao dịch như đặt phòng, thanh toán, hủy "
        "đơn và đánh giá. Phía vận hành gồm Lễ tân/Chủ cơ sở xử lý nghiệp vụ hàng ngày và Quản trị viên điều hành "
        "danh mục, phân quyền và báo cáo toàn chuỗi."
    )})
    blocks.append({"type": "figure", "path": "fig02_usecase_overview.png",
                   "caption": "Hình 3.1: Sơ đồ Use Case tổng quát hệ thống Quản lý Khách sạn và Homestay LuxStay"})

    blocks.append({"type": "p", "text": (
        "Để làm rõ các ràng buộc phụ thuộc (<<include>>) và mở rộng tùy chọn (<<extend>>) trong phân hệ quan trọng "
        "nhất của hệ thống, Hình 3.2 trình bày sơ đồ Use Case phân rã cho phân hệ Đặt phòng, Lưu trú và Thanh toán. "
        "Theo đó, mọi thao tác Đặt phòng trực tuyến bắt buộc phải bao gồm bước Kiểm tra phòng trống và Tính tổng tiền "
        "(kèm thuế VAT), còn bước Áp dụng mã khuyến mãi là nhánh mở rộng tùy chọn khi khách hàng sở hữu Voucher."
    )})
    blocks.append({"type": "figure", "path": "fig03_usecase_booking.png",
                   "caption": "Hình 3.2: Sơ đồ Use Case chi tiết phân hệ Đặt phòng, Check-in/Check-out và Thanh toán"})

    blocks.append({"type": "h3", "text": "3.3.1. Đặc tả chi tiết các Use Case trọng tâm"})
    blocks.append({"type": "p", "text": (
        "Dưới đây là đặc tả chi tiết cho 10 Use Case trọng yếu nhất, làm cơ sở trực tiếp để lập trình các Controller, "
        "Service và xây dựng kịch bản kiểm thử ở các chương sau."
    )})

    uc_specs = [
        ("Bảng 3.3: Đặc tả Use Case UC-01 — Xem và Tìm kiếm Homestay / Phòng trống", [
            ["Mã & Tên Use Case", "UC-01: Xem và Tìm kiếm Homestay / Phòng trống"],
            ["Tác nhân chính", "Khách vãng lai (Guest), Khách hàng (Customer)"],
            ["Mô tả ngắn", "Cho phép người dùng duyệt danh sách 30+ cơ sở lưu trú và tìm phòng còn trống theo khu vực, ngày nhận/trả và số khách."],
            ["Tiền điều kiện", "Hệ thống đang hoạt động bình thường và cơ sở dữ liệu LuxStayDb có dữ liệu khu vực, homestay/phòng đang kích hoạt (IsActive = true)."],
            ["Luồng sự kiện chính",
             "1. Người dùng truy cập trang chủ hoặc trang Tìm kiếm.\n"
             "2. Người dùng chọn Khu vực (Miền Bắc / Miền Trung / Miền Nam), ngày Check-in, ngày Check-out và số khách.\n"
             "3. Người dùng nhấn nút 'Tìm phòng'.\n"
             "4. Hệ thống kiểm tra hợp lệ ngày (CheckOut > CheckIn ≥ ngày hiện tại).\n"
             "5. Hệ thống truy vấn Homestay/Phòng thuộc khu vực có sức chứa phù hợp và không có đơn đặt phòng chồng lấn (trạng thái khác Cancelled/NoShow).\n"
             "6. Hệ thống hiển thị danh sách kết quả phân trang dạng thẻ kèm giá/đêm, điểm đánh giá và số phòng trống."],
            ["Luồng rẽ nhánh / Ngoại lệ",
             "4a. Ngày trả nhỏ hơn hoặc bằng ngày nhận: Hệ thống báo lỗi 'Ngày trả phòng phải sau ngày nhận phòng'.\n"
             "5a. Không có phòng trống phù hợp: Hệ thống hiển thị thông báo và gợi ý các cơ sở tương tự trong cùng khu vực."],
            ["Hậu điều kiện", "Danh sách cơ sở phù hợp được hiển thị chính xác theo thời gian thực."]
        ]),
        ("Bảng 3.4: Đặc tả Use Case UC-02 — Lọc theo Khu vực, Khoảng giá và Tiện nghi", [
            ["Mã & Tên Use Case", "UC-02: Lọc theo Khu vực, Khoảng giá và Tiện nghi"],
            ["Tác nhân chính", "Khách vãng lai (Guest), Khách hàng (Customer)"],
            ["Mô tả ngắn", "Thu hẹp kết quả tìm kiếm bằng nhiều tiêu chí kết hợp và sắp xếp theo giá hoặc điểm đánh giá."],
            ["Tiền điều kiện", "Người dùng đang ở màn hình danh sách Homestay/Khách sạn."],
            ["Luồng sự kiện chính",
             "1. Người dùng chọn một hoặc nhiều bộ lọc: Loại hình (Khách sạn/Homestay/Villa), Khoảng giá (MinPrice – MaxPrice), Tiện nghi (Hồ bơi vô cực, Spa, Bãi biển riêng, Bếp riêng), Điểm đánh giá tối thiểu.\n"
             "2. Người dùng chọn tiêu chí sắp xếp (Giá tăng dần, Giá giảm dần, Đánh giá cao nhất).\n"
             "3. Hệ thống xây dựng biểu thức truy vấn LINQ động kết hợp bảng Homestays và HomestayAmenities.\n"
             "4. Hệ thống trả về danh sách lọc kèm tổng số kết quả tìm thấy."],
            ["Luồng rẽ nhánh / Ngoại lệ", "1a. Khoảng giá nhập MinPrice > MaxPrice: Hệ thống tự động cảnh báo hoặc hoán đổi hợp lệ."],
            ["Hậu điều kiện", "Giao diện cập nhật danh sách kết quả khớp đồng thời tất cả tiêu chí đã chọn."]
        ]),
        ("Bảng 3.5: Đặc tả Use Case UC-03 — Đăng ký và Đăng nhập tài khoản", [
            ["Mã & Tên Use Case", "UC-03: Đăng ký và Đăng nhập tài khoản"],
            ["Tác nhân chính", "Khách vãng lai, Khách hàng, Lễ tân, Quản trị viên"],
            ["Mô tả ngắn", "Tạo tài khoản mới cho khách hàng và xác thực quyền truy cập theo vai trò (RBAC)."],
            ["Tiền điều kiện", "Người dùng chưa đăng nhập vào phiên làm việc hiện tại."],
            ["Luồng sự kiện chính",
             "1. Với Đăng ký: Người dùng nhập Họ tên, Email, SĐT, Mật khẩu và Xác nhận mật khẩu.\n"
             "2. Hệ thống kiểm tra định dạng Email/SĐT, kiểm tra Email chưa tồn tại trong bảng Users.\n"
             "3. Hệ thống băm mật khẩu (PBKDF2 + Salt), gán Role = 'Customer', lưu bản ghi mới vào LuxStayDb.\n"
             "4. Với Đăng nhập: Người dùng nhập Email và Mật khẩu; hệ thống xác minh mã băm và kiểm tra IsActive = true.\n"
             "5. Hệ thống phát hành Cookie xác thực chứa Claims (UserId, FullName, Email, Role) và điều hướng về trang tương ứng vai trò."],
            ["Luồng rẽ nhánh / Ngoại lệ",
             "2a. Email đã tồn tại: Thông báo 'Email này đã được đăng ký'.\n"
             "4a. Sai mật khẩu hoặc tài khoản bị khóa: Thông báo lỗi chung tránh lộ thông tin tài khoản và ghi log cảnh báo."],
            ["Hậu điều kiện", "Phiên đăng nhập an toàn được thiết lập; người dùng truy cập được các chức năng thuộc vai trò của mình."]
        ]),
        ("Bảng 3.6: Đặc tả Use Case UC-04 — Đặt phòng trực tuyến và Chọn dịch vụ bổ sung", [
            ["Mã & Tên Use Case", "UC-04: Đặt phòng trực tuyến và Chọn dịch vụ bổ sung"],
            ["Tác nhân chính", "Khách hàng (Customer)"],
            ["Mô tả ngắn", "Khách hàng thực hiện đặt phòng/căn homestay, chọn dịch vụ đi kèm, áp dụng voucher và xác nhận đơn."],
            ["Tiền điều kiện", "Khách hàng đã đăng nhập; đã chọn cơ sở lưu trú, hạng phòng/phòng và khoảng ngày lưu trú hợp lệ."],
            ["Luồng sự kiện chính",
             "1. Khách hàng nhấn 'Đặt ngay' tại trang chi tiết Homestay/Phòng.\n"
             "2. Hệ thống hiển thị biểu mẫu đặt phòng với thông tin phòng, ngày nhận – trả, số đêm và giá cơ bản.\n"
             "3. Khách hàng chọn số lượng khách, chọn thêm dịch vụ bổ sung (đưa đón sân bay, ăn sáng, spa) và nhập mã Voucher (nếu có).\n"
             "4. Hệ thống tính tổng tiền phòng + dịch vụ + thuế VAT (8% hoặc 10%) - giảm giá Voucher.\n"
             "5. Khách hàng xác nhận đặt phòng (kèm CSRF Token).\n"
             "6. Hệ thống mở Transaction mức Serializable, kiểm tra lại lần cuối không có booking trùng lịch, sinh mã BookingCode duy nhất (VD: LSX-261225-001), lưu bảng Bookings, BookingServices và Invoices, sau đó Commit."],
            ["Luồng rẽ nhánh / Ngoại lệ",
             "3a. Mã Voucher hết hạn hoặc hết lượt dùng: Báo lỗi và giữ nguyên tổng tiền gốc.\n"
             "6a. Phát hiện trùng lịch do người khác vừa đặt trước đó: Rollback giao dịch và thông báo 'Rất tiếc, phòng vừa được đặt bởi khách hàng khác'."],
            ["Hậu điều kiện", "Đơn đặt phòng mới được lưu ở trạng thái Pending cùng hóa đơn tạm tính và lịch phòng được giữ chỗ."]
        ]),
        ("Bảng 3.7: Đặc tả Use Case UC-05 — Thanh toán và Xem hóa đơn điện tử", [
            ["Mã & Tên Use Case", "UC-05: Thanh toán và Xem hóa đơn điện tử"],
            ["Tác nhân chính", "Khách hàng (Customer), Lễ tân (Staff)"],
            ["Mô tả ngắn", "Xác nhận thanh toán tiền đặt cọc hoặc toàn bộ hóa đơn và hiển thị/in hóa đơn chi tiết."],
            ["Tiền điều kiện", "Đơn đặt phòng và bản ghi Invoice tương ứng đã tồn tại trong hệ thống."],
            ["Luồng sự kiện chính",
             "1. Khách hàng chọn phương thức thanh toán (Chuyển khoản QR / Thanh toán tại quầy / Cổng thanh toán mô phỏng).\n"
             "2. Hệ thống ghi nhận mã giao dịch, số tiền đã thanh toán và thời điểm thanh toán vào bảng Invoices.\n"
             "3. Nếu thanh toán đủ cọc (≥30%) hoặc 100%, hệ thống cập nhật trạng thái hóa đơn (DepositPaid / Paid) và chuyển Booking sang Confirmed.\n"
             "4. Hiển thị hóa đơn điện tử gồm đầy đủ khoản mục tiền phòng, dịch vụ, giảm giá, VAT và nút in PDF."],
            ["Luồng rẽ nhánh / Ngoại lệ", "2a. Giao dịch thất bại hoặc quá thời gian giữ chỗ (15 phút): Giữ nguyên trạng thái Unpaid để khách thử lại."],
            ["Hậu điều kiện", "Thông tin thanh toán được ghi nhận chính xác, đồng bộ với báo cáo doanh thu."]
        ]),
        ("Bảng 3.8: Đặc tả Use Case UC-06 — Quản lý lịch sử đặt phòng và Hủy đặt phòng", [
            ["Mã & Tên Use Case", "UC-06: Quản lý lịch sử đặt phòng và Hủy đặt phòng"],
            ["Tác nhân chính", "Khách hàng (Customer)"],
            ["Mô tả ngắn", "Cho phép khách hàng theo dõi tất cả đơn đã đặt và hủy đơn theo quy định thời hạn."],
            ["Tiền điều kiện", "Khách hàng đã đăng nhập và có ít nhất một đơn đặt phòng thuộc UserId của mình."],
            ["Luồng sự kiện chính",
             "1. Khách hàng mở mục 'Đơn đặt phòng của tôi'.\n"
             "2. Hệ thống truy vấn danh sách Booking của UserId hiện tại, sắp xếp mới nhất trước.\n"
             "3. Khách hàng chọn một đơn ở trạng thái Pending hoặc Confirmed và nhấn 'Hủy phòng', nhập lý do hủy.\n"
             "4. Hệ thống kiểm tra khoảng cách tới ngày Check-in (hủy trước ≥48 giờ: miễn phí; dưới 48 giờ: áp dụng phí hủy theo chính sách).\n"
             "5. Hệ thống cập nhật Booking.Status = Cancelled, giải phóng lịch phòng và ghi nhận trạng thái hoàn cọc (nếu có)."],
            ["Luồng rẽ nhánh / Ngoại lệ", "3a. Đơn đã CheckedIn hoặc CheckedOut: Hệ thống vô hiệu hóa nút hủy và thông báo không thể hủy."],
            ["Hậu điều kiện", "Đơn chuyển sang Cancelled, phòng lập tức khả dụng trở lại cho khách hàng khác."]
        ]),
        ("Bảng 3.9: Đặc tả Use Case UC-07 — Gửi đánh giá và Xếp hạng cơ sở lưu trú", [
            ["Mã & Tên Use Case", "UC-07: Gửi đánh giá và Xếp hạng cơ sở lưu trú"],
            ["Tác nhân chính", "Khách hàng (Customer)"],
            ["Mô tả ngắn", "Thu thập đánh giá xác thực từ khách đã trải nghiệm để cập nhật điểm uy tín của Homestay/Khách sạn."],
            ["Tiền điều kiện", "Khách hàng có đơn đặt phòng đã hoàn tất (CheckedOut/Completed) và chưa gửi đánh giá cho đơn đó."],
            ["Luồng sự kiện chính",
             "1. Khách hàng truy cập chi tiết đơn đã hoàn tất và chọn 'Viết đánh giá'.\n"
             "2. Chọn điểm đánh giá từ 1 đến 10 sao và nhập nội dung nhận xét.\n"
             "3. Hệ thống kiểm tra chống spam/trùng lặp (mỗi BookingId tối đa 1 Review).\n"
             "4. Lưu bản ghi vào bảng Reviews và tính toán cập nhật lại Homestay.RatingAvg và Homestay.ReviewsCount trong cùng giao dịch."],
            ["Luồng rẽ nhánh / Ngoại lệ", "3a. Đơn chưa hoàn tất lưu trú: Từ chối gửi đánh giá nhằm đảm bảo tính chân thực 100%."],
            ["Hậu điều kiện", "Đánh giá mới hiển thị công khai và điểm trung bình cơ sở được cập nhật tức thì."]
        ]),
        ("Bảng 3.10: Đặc tả Use Case UC-08 — Xác nhận đơn, Check-in và Check-out tại quầy", [
            ["Mã & Tên Use Case", "UC-08: Xác nhận đơn, Check-in và Check-out tại quầy"],
            ["Tác nhân chính", "Lễ tân / Chủ cơ sở (Staff/Host)"],
            ["Mô tả ngắn", "Điều phối toàn bộ vòng đời đón khách, ghi nhận dịch vụ bổ sung và trả phòng tại quầy lễ tân."],
            ["Tiền điều kiện", "Nhân viên đăng nhập bằng tài khoản có vai trò Staff hoặc Admin."],
            ["Luồng sự kiện chính",
             "1. Lễ tân mở danh sách đơn đến hôm nay hoặc sơ đồ phòng (Room Rack).\n"
             "2. Khi khách đến: đối chiếu mã BookingCode và CCCD, nhấn 'Check-in'. Hệ thống cập nhật Booking.Status = CheckedIn, ActualCheckInTime = DateTime.Now và Room.Status = Occupied.\n"
             "3. Trong thời gian ở: nếu khách dùng thêm dịch vụ (Spa, Minibar, Đưa đón), lễ tân thêm vào BookingServices.\n"
             "4. Khi khách trả phòng: lễ tân nhấn 'Check-out'. Hệ thống tự động cộng dồn tiền phòng + dịch vụ phát sinh + phụ thu trả muộn (nếu có) - cọc đã trả.\n"
             "5. Xác nhận thu đủ tiền, cập nhật Invoice.PaidStatus = Paid, Booking.Status = CheckedOut và tự động chuyển Room.Status = Cleaning."],
            ["Luồng rẽ nhánh / Ngoại lệ", "2a. Phòng được gán chưa dọn xong (Cleaning): Hệ thống cho phép lễ tân đổi sang phòng trống cùng hạng (Room Reassignment)."],
            ["Hậu điều kiện", "Vòng đời lưu trú khép kín, doanh thu ghi nhận vào hệ thống và bộ phận buồng phòng nhận thông báo dọn phòng."]
        ]),
        ("Bảng 3.11: Đặc tả Use Case UC-11 — Quản lý Homestay, Hạng phòng, Phòng và Tiện nghi", [
            ["Mã & Tên Use Case", "UC-11: Quản lý Homestay, Hạng phòng, Phòng và Tiện nghi"],
            ["Tác nhân chính", "Quản trị viên (Admin), Chủ cơ sở (Host)"],
            ["Mô tả ngắn", "Quản trị toàn diện dữ liệu danh mục cơ sở lưu trú, hạng phòng, số phòng và tiện ích đi kèm."],
            ["Tiền điều kiện", "Người dùng đã đăng nhập với quyền Admin hoặc Host."],
            ["Luồng sự kiện chính",
             "1. Quản trị viên vào phân hệ Quản lý cơ sở lưu trú.\n"
             "2. Thực hiện Thêm mới / Chỉnh sửa thông tin Homestay (Tên, Khu vực, Địa chỉ, Mô tả, Ảnh đại diện, Giá cơ bản) và tích chọn các Tiện nghi (bảng HomestayAmenities).\n"
             "3. Khai báo các Hạng phòng (RoomTypes: Deluxe, Suite, Villa nguyên căn) và danh sách Số phòng cụ thể (Rooms: P101, P102, V01...).\n"
             "4. Nhấn Lưu; hệ thống kiểm tra ràng buộc dữ liệu và cập nhật vào LuxStayDb."],
            ["Luồng rẽ nhánh / Ngoại lệ", "2a. Xóa cơ sở đang có đơn đặt phòng tương lai: Hệ thống không cho xóa cứng (Hard Delete) mà chuyển sang ẩn tạm thời (Soft Delete: IsActive = false) để bảo toàn lịch sử kế toán."],
            ["Hậu điều kiện", "Dữ liệu danh mục đồng bộ ngay lập tức lên cổng đặt phòng khách hàng."]
        ]),
        ("Bảng 3.12: Đặc tả Use Case UC-14 — Thống kê doanh thu và Báo cáo công suất phòng", [
            ["Mã & Tên Use Case", "UC-14: Thống kê doanh thu và Báo cáo công suất phòng"],
            ["Tác nhân chính", "Quản trị viên (Admin)"],
            ["Mô tả ngắn", "Tổng hợp chỉ số KPI kinh doanh (Doanh thu, Công suất phòng, Top cơ sở, Phân bổ theo vùng miền) theo thời gian."],
            ["Tiền điều kiện", "Quản trị viên đã đăng nhập vào trang Admin Dashboard."],
            ["Luồng sự kiện chính",
             "1. Quản trị viên chọn kỳ báo cáo (Theo tháng, quý, năm hoặc khoảng ngày tùy chọn) và bộ lọc Khu vực.\n"
             "2. Hệ thống tổng hợp dữ liệu từ bảng Invoices (PaidStatus = Paid) và Bookings (CheckedIn/CheckedOut).\n"
             "3. Tính toán các chỉ số: Tổng doanh thu, Số đơn thành công, Tỷ lệ hủy phòng, Công suất phòng (Occupancy Rate = Tổng đêm đã bán / Tổng đêm khả dụng × 100%) và RevPAR.\n"
             "4. Hiển thị biểu đồ trực quan và bảng xếp hạng Top Homestay doanh thu cao nhất."],
            ["Luồng rẽ nhánh / Ngoại lệ", "2a. Kỳ báo cáo không có giao dịch: Hiển thị giá trị 0 và thông báo 'Chưa có dữ liệu phát sinh trong khoảng thời gian đã chọn'."],
            ["Hậu điều kiện", "Ban quản lý có số liệu chính xác phục vụ điều chỉnh giá và chiến dịch khuyến mãi."]
        ]),
    ]
    for cap, rows in uc_specs:
        blocks.append({"type": "table", "caption": cap, "headers": ["Thuộc tính", "Nội dung đặc tả"], "rows": rows})

    # 3.4 Dynamic Modeling
    blocks.append({"type": "h2", "text": "3.4. Mô hình hóa quy trình nghiệp vụ và hành vi hệ thống"})
    blocks.append({"type": "p", "text": (
        "Để mô tả rõ luồng phối hợp giữa các bên liên quan và trình tự trao đổi thông điệp giữa các thành phần "
        "phần mềm, hệ thống được mô hình hóa bằng Sơ đồ hoạt động (Activity Diagram), Sơ đồ tuần tự (Sequence Diagram) "
        "và Sơ đồ chuyển đổi trạng thái (State Machine Diagram)."
    )})
    blocks.append({"type": "h3", "text": "3.4.1. Sơ đồ hoạt động quy trình Đặt phòng – Check-in – Check-out"})
    blocks.append({"type": "p", "text": (
        "Hình 3.3 chia thành 3 làn bơi (Swimlanes) đại diện cho Khách hàng, Hệ thống LuxStay và Lễ tân/Quản lý. "
        "Quy trình nhấn mạnh điểm kiểm soát phòng trống trước khi cho phép nhập thông tin đặt phòng, cơ chế giữ "
        "lịch tự động và bước chuyển phòng sang trạng thái dọn dẹp (Cleaning) ngay sau khi trả phòng."
    )})
    blocks.append({"type": "figure", "path": "fig04_activity_booking.png",
                   "caption": "Hình 3.3: Sơ đồ hoạt động quy trình Đặt phòng, Check-in và Check-out trên hệ thống LuxStay"})

    blocks.append({"type": "h3", "text": "3.4.2. Sơ đồ tuần tự nghiệp vụ Đặt phòng và Tìm kiếm phòng"})
    blocks.append({"type": "p", "text": (
        "Hình 3.4 mô tả chi tiết cơ chế phối hợp giữa BookingController, BookingService, IUnitOfWork và SQL Server "
        "trong nghiệp vụ tạo đơn đặt phòng. Điểm cốt lõi là việc bao bọc toàn bộ bước kiểm tra trùng lịch và ghi "
        "dữ liệu vào bên trong một giao dịch mức cô lập Serializable (BeginTransactionAsync) nhằm đảm bảo an toàn "
        "tuyệt đối trước các yêu cầu đồng thời (Concurrency Control)."
    )})
    blocks.append({"type": "figure", "path": "fig05_sequence_booking.png",
                   "caption": "Hình 3.4: Sơ đồ tuần tự nghiệp vụ Đặt phòng và kiểm soát chống trùng lịch (Overbooking)"})

    blocks.append({"type": "p", "text": (
        "Trong khi đó, Hình 3.5 thể hiện luồng xử lý tìm kiếm và lọc danh sách Homestay/Phòng trống. Nhờ áp dụng "
        "AsNoTracking() kết hợp Eager Loading và phân trang tại tầng cơ sở dữ liệu (Skip/Take), tải bộ nhớ máy chủ "
        "giảm thiểu đáng kể trong các đợt truy cập cao điểm."
    )})
    blocks.append({"type": "figure", "path": "fig06_sequence_search.png",
                   "caption": "Hình 3.5: Sơ đồ tuần tự nghiệp vụ Tìm kiếm và Lọc Homestay / Phòng trống"})

    blocks.append({"type": "h3", "text": "3.4.3. Sơ đồ chuyển đổi trạng thái Đơn đặt phòng và Phòng"})
    blocks.append({"type": "p", "text": (
        "Một hệ thống quản lý khách sạn chuẩn mực đòi hỏi quản lý chặt chẽ hai máy trạng thái song song: trạng thái "
        "của Đơn đặt phòng (BookingStatus) và trạng thái vật lý của Phòng/Căn Homestay (RoomStatus). Hình 3.6 quy "
        "định các bước chuyển trạng thái hợp lệ nhằm ngăn ngừa lỗi nghiệp vụ (chẳng hạn không cho phép Check-out một "
        "đơn đang ở trạng thái Pending hoặc giao một phòng đang ở trạng thái Maintenance cho khách)."
    )})
    blocks.append({"type": "figure", "path": "fig09_state_booking.png",
                   "caption": "Hình 3.6: Sơ đồ trạng thái vòng đời Đơn đặt phòng (BookingStatus) và Tình trạng phòng (RoomStatus)"})

    # 3.5 System Architecture
    blocks.append({"type": "h2", "text": "3.5. Thiết kế kiến trúc tổng thể hệ thống"})
    blocks.append({"type": "p", "text": (
        "Hệ thống LuxStay được tổ chức theo kiến trúc phân tầng dạng module (Modular Layered Architecture) như minh "
        "họa ở sơ đồ kiến trúc bên dưới, ánh xạ trực tiếp vào giải pháp homestayweb.sln. "
        "Các tầng giao tiếp với nhau thông qua giao diện trừu tượng (Interfaces) được quản lý bởi Dependency Injection "
        "Container của ASP.NET Core 8.0:"
    )})
    blocks.append({"type": "bullets", "items": [
        "Tầng trình bày (Client & homestayweb MVC): Chịu trách nhiệm giao tiếp HTTP, định tuyến, xác thực người dùng, kiểm tra dữ liệu đầu vào (ModelState) và kết xuất giao diện Razor View chuẩn Responsive.",
        "Tầng nghiệp vụ (Business Logic / Service Layer): Đóng gói toàn bộ quy tắc kinh doanh phức tạp gồm BookingService (kiểm tra trùng lịch, chuyển trạng thái), PricingService (tính giá theo đêm, phụ thu cuối tuần, giảm giá voucher, thuế VAT), HomestayService và ReportService.",
        "Tầng truy cập dữ liệu (Core.Database): Đóng gói ApplicationDbContext, 12 lớp thực thể Entity, cấu hình Fluent API, Generic Repository, các Specialized Repository và UnitOfWork quản lý giao dịch.",
        "Tầng lưu trữ (Microsoft SQL Server — LuxStayDb): Đảm bảo lưu trữ bền vững, toàn vẹn tham chiếu khóa ngoại và tối ưu tốc độ truy xuất bằng chỉ mục."
    ]})
    blocks.append({"type": "figure", "path": "fig01_system_architecture.png",
                   "caption": "Hình 3.7: Sơ đồ kiến trúc phân tầng tổng thể hệ thống Quản lý Khách sạn và Homestay LuxStay"})

    # 3.6 Database Design
    blocks.append({"type": "h2", "text": "3.6. Thiết kế cơ sở dữ liệu LuxStayDb"})
    blocks.append({"type": "p", "text": (
        "Cơ sở dữ liệu LuxStayDb được thiết kế gồm 7 thực thể nền tảng quản lý danh mục và tương tác "
        "(Regions, Homestays, Amenities, HomestayAmenities, Users, Bookings, Reviews), đồng "
        "thời mở rộng thêm 6 thực thể chuyên sâu cho quản lý Khách sạn & Homestay chuyên nghiệp (RoomTypes, Rooms, "
        "Services, BookingServices, Invoices, Promotions), tạo thành mô hình dữ liệu hoàn chỉnh gồm 13 bảng quan hệ "
        "đạt dạng chuẩn 3NF (Third Normal Form)."
    )})
    blocks.append({"type": "figure", "path": "fig07_erd.png",
                   "caption": "Hình 3.8: Sơ đồ thực thể kết hợp (ERD) cơ sở dữ liệu LuxStayDb"})

    blocks.append({"type": "h3", "text": "3.6.1. Nguyên tắc chuẩn hóa và các mối quan hệ chính"})
    blocks.append({"type": "bullets", "items": [
        "Quan hệ 1 – N giữa Regions và Homestays: Mỗi khu vực (Miền Bắc, Miền Trung, Miền Nam hoặc tỉnh/thành) chứa nhiều cơ sở lưu trú; mỗi cơ sở thuộc đúng một khu vực chính.",
        "Quan hệ N – M giữa Homestays và Amenities: Được chuẩn hóa thông qua bảng trung gian HomestayAmenities với khóa chính tổng hợp (HomestayId, AmenityId), cho phép mỗi cơ sở sở hữu linh hoạt nhiều tiện nghi.",
        "Quan hệ phân cấp 1 – N giữa Homestays → RoomTypes → Rooms: Cho phép hệ thống quản lý thống nhất cả mô hình Homestay nguyên căn (1 RoomType – 1 hoặc vài căn Villa) lẫn Khách sạn nhiều tầng (nhiều Hạng phòng Standard/Deluxe/Suite, mỗi hạng có nhiều Số phòng P101, P102...).",
        "Quan hệ 1 – N giữa Users, Rooms với Bookings và 1 – 1 giữa Bookings với Invoices: Mỗi đơn đặt phòng gắn chặt với một khách hàng, một phòng cụ thể, có thể áp dụng tối đa một mã khuyến mãi (Promotions, quan hệ 0..1) và sinh ra đúng một hóa đơn thanh toán (Invoices).",
        "Quan hệ N – M giữa Bookings và Services qua BookingServices: Lưu lại đơn giá tại thời điểm sử dụng (UnitPrice snapshot) nhằm đảm bảo việc điều chỉnh bảng giá dịch vụ sau này không làm sai lệch hóa đơn lịch sử."
    ]})

    blocks.append({"type": "h3", "text": "3.6.2. Đặc tả chi tiết cấu trúc các bảng dữ liệu"})
    db_tables = [
        ("Bảng 3.13: Đặc tả bảng Regions (Khu vực địa lý)", [
            ["Id", "INT", "PK, IDENTITY(1,1)", "Mã định danh duy nhất của khu vực"],
            ["Name", "NVARCHAR(100)", "NOT NULL, UNIQUE", "Tên khu vực (VD: Miền Bắc, Miền Trung, Miền Nam)"],
            ["Slug", "NVARCHAR(120)", "NOT NULL, UNIQUE", "Chuỗi đường dẫn thân thiện SEO (VD: mien-bac)"],
            ["Description", "NVARCHAR(500)", "NULL", "Mô tả khái quát đặc trưng du lịch khu vực"],
            ["ImageUrl", "NVARCHAR(500)", "NULL", "Đường dẫn ảnh đại diện khu vực"],
            ["DisplayOrder", "INT", "NOT NULL, DEFAULT 0", "Thứ tự ưu tiên hiển thị trên menu và trang chủ"]
        ]),
        ("Bảng 3.14: Đặc tả bảng Homestays (Cơ sở Khách sạn & Homestay)", [
            ["Id", "INT", "PK, IDENTITY(1,1)", "Mã định danh cơ sở lưu trú"],
            ["RegionId", "INT", "FK → Regions(Id), NOT NULL", "Khóa ngoại liên kết khu vực địa lý"],
            ["HostUserId", "INT", "FK → Users(Id), NULL", "Khóa ngoại trỏ tới tài khoản chủ cơ sở/quản lý"],
            ["Name", "NVARCHAR(200)", "NOT NULL", "Tên cơ sở (VD: Mây Homestay – Sapa, Sunset – Phú Quốc)"],
            ["PropertyType", "NVARCHAR(30)", "NOT NULL, DEFAULT 'Homestay'", "Loại hình: Homestay, Hotel, Villa, Resort"],
            ["Address", "NVARCHAR(300)", "NOT NULL", "Địa chỉ chi tiết của cơ sở lưu trú"],
            ["Description", "NVARCHAR(MAX)", "NULL", "Mô tả chi tiết kiến trúc, cảnh quan, trải nghiệm"],
            ["BasePrice", "DECIMAL(18,2)", "NOT NULL, CHECK > 0", "Giá niêm yết tham khảo mỗi đêm (VNĐ)"],
            ["ImageUrl", "NVARCHAR(500)", "NULL", "URL ảnh đại diện hiển thị trên thẻ Luxury Card"],
            ["RatingAvg", "DECIMAL(3,1)", "NOT NULL, DEFAULT 0", "Điểm đánh giá trung bình (thang 0.0 – 10.0)"],
            ["ReviewsCount", "INT", "NOT NULL, DEFAULT 0", "Tổng số lượt đánh giá đã được xác thực"],
            ["IsActive", "BIT", "NOT NULL, DEFAULT 1", "Trạng thái hoạt động (Soft Delete khi = 0)"],
            ["CreatedAt", "DATETIME2", "NOT NULL, DEFAULT GETUTCDATE()", "Thời điểm tạo bản ghi trên hệ thống"]
        ]),
        ("Bảng 3.15: Đặc tả bảng RoomTypes (Hạng phòng / Loại căn)", [
            ["Id", "INT", "PK, IDENTITY(1,1)", "Mã hạng phòng"],
            ["HomestayId", "INT", "FK → Homestays(Id), NOT NULL", "Thuộc cơ sở lưu trú nào"],
            ["TypeName", "NVARCHAR(120)", "NOT NULL", "Tên hạng phòng (Standard, Deluxe View Biển, Villa 3PN)"],
            ["MaxGuests", "INT", "NOT NULL, CHECK > 0", "Số khách tiêu chuẩn tối đa"],
            ["AreaSqm", "DECIMAL(6,1)", "NULL", "Diện tích phòng tính theo mét vuông (m²)"],
            ["PricePerNight", "DECIMAL(18,2)", "NOT NULL, CHECK > 0", "Giá phòng ngày thường (VNĐ/đêm)"],
            ["WeekendPrice", "DECIMAL(18,2)", "NULL", "Giá áp dụng thứ Sáu, thứ Bảy và ngày lễ"],
            ["BedConfig", "NVARCHAR(100)", "NULL", "Cấu hình giường (VD: 1 giường King + 1 Sofa Bed)"],
            ["Description", "NVARCHAR(1000)", "NULL", "Mô tả chi tiết nội thất và hướng nhìn"]
        ]),
        ("Bảng 3.16: Đặc tả bảng Rooms (Danh sách phòng vật lý)", [
            ["Id", "INT", "PK, IDENTITY(1,1)", "Mã phòng vật lý"],
            ["RoomTypeId", "INT", "FK → RoomTypes(Id), NOT NULL", "Thuộc hạng phòng nào"],
            ["RoomNumber", "NVARCHAR(30)", "NOT NULL", "Số hiệu phòng/căn (VD: P101, P205, Villa-01)"],
            ["Floor", "INT", "NOT NULL, DEFAULT 1", "Tầng hoặc khu vực phân khu"],
            ["Status", "NVARCHAR(25)", "NOT NULL, DEFAULT 'Available'", "Available | Reserved | Occupied | Cleaning | Maintenance"],
            ["Notes", "NVARCHAR(500)", "NULL", "Ghi chú tình trạng thiết bị hoặc dọn phòng"]
        ]),
        ("Bảng 3.17: Đặc tả bảng Amenities và HomestayAmenities (Tiện nghi)", [
            ["Amenities.Id", "INT", "PK, IDENTITY(1,1)", "Mã tiện nghi (Hồ bơi vô cực, Spa, Nhà hàng, Bãi biển riêng)"],
            ["Amenities.Name", "NVARCHAR(100)", "NOT NULL, UNIQUE", "Tên tiện nghi hiển thị cho khách hàng"],
            ["Amenities.IconClass", "NVARCHAR(80)", "NULL", "Lớp biểu tượng Font Awesome 6 (VD: fas fa-swimmer)"],
            ["Amenities.Category", "NVARCHAR(50)", "NULL", "Nhóm tiện nghi (Thư giãn, Ẩm thực, Tiện ích chung)"],
            ["HomestayAmenities.HomestayId", "INT", "PK, FK → Homestays(Id)", "Khóa chính kép phần 1 liên kết cơ sở lưu trú"],
            ["HomestayAmenities.AmenityId", "INT", "PK, FK → Amenities(Id)", "Khóa chính kép phần 2 liên kết tiện nghi"],
            ["HomestayAmenities.IsHighlight", "BIT", "NOT NULL, DEFAULT 0", "Đánh dấu tiện nghi nổi bật ưu tiên hiển thị trên thẻ"]
        ]),
        ("Bảng 3.18: Đặc tả bảng Users (Người dùng và Phân quyền)", [
            ["Id", "INT", "PK, IDENTITY(1,1)", "Mã định danh người dùng"],
            ["FullName", "NVARCHAR(150)", "NOT NULL", "Họ và tên đầy đủ"],
            ["Email", "NVARCHAR(150)", "NOT NULL, UNIQUE", "Địa chỉ email đăng nhập và nhận xác nhận đặt phòng"],
            ["PasswordHash", "NVARCHAR(500)", "NOT NULL", "Chuỗi băm mật khẩu an toàn (PBKDF2/BCrypt)"],
            ["PhoneNumber", "NVARCHAR(20)", "NULL", "Số điện thoại liên hệ xác nhận Check-in"],
            ["IdentityCard", "NVARCHAR(20)", "NULL", "Số CCCD/Hộ chiếu phục vụ khai báo lưu trú"],
            ["Role", "NVARCHAR(20)", "NOT NULL, DEFAULT 'Customer'", "Vai trò phân quyền: Admin | Staff | Host | Customer"],
            ["IsActive", "BIT", "NOT NULL, DEFAULT 1", "Trạng thái kích hoạt tài khoản"],
            ["CreatedAt", "DATETIME2", "NOT NULL, DEFAULT GETUTCDATE()", "Ngày đăng ký tài khoản"]
        ]),
        ("Bảng 3.19: Đặc tả bảng Bookings (Đơn đặt phòng)", [
            ["Id", "INT", "PK, IDENTITY(1,1)", "Mã khóa chính đơn đặt phòng"],
            ["BookingCode", "NVARCHAR(30)", "NOT NULL, UNIQUE", "Mã đơn hiển thị cho khách (VD: LSX-261225-001)"],
            ["UserId", "INT", "FK → Users(Id), NOT NULL", "Khách hàng thực hiện đặt phòng"],
            ["HomestayId", "INT", "FK → Homestays(Id), NOT NULL", "Cơ sở lưu trú được đặt"],
            ["RoomId", "INT", "FK → Rooms(Id), NOT NULL", "Phòng/căn cụ thể được gán cho đơn đặt"],
            ["PromotionId", "INT", "FK → Promotions(Id), NULL", "Mã khuyến mãi áp dụng (nếu có)"],
            ["CheckInDate", "DATE", "NOT NULL", "Ngày nhận phòng dự kiến"],
            ["CheckOutDate", "DATE", "NOT NULL, CHECK > CheckInDate", "Ngày trả phòng dự kiến"],
            ["ActualCheckIn", "DATETIME2", "NULL", "Thời điểm lễ tân bấm Check-in thực tế"],
            ["ActualCheckOut", "DATETIME2", "NULL", "Thời điểm lễ tân bấm Check-out thực tế"],
            ["GuestCount", "INT", "NOT NULL, CHECK > 0", "Số lượng khách lưu trú"],
            ["TotalAmount", "DECIMAL(18,2)", "NOT NULL", "Tổng giá trị dự kiến/chốt cuối cùng (VNĐ)"],
            ["Status", "NVARCHAR(25)", "NOT NULL, DEFAULT 'Pending'", "Pending | Confirmed | CheckedIn | CheckedOut | Completed | Cancelled | NoShow"],
            ["SpecialRequests", "NVARCHAR(500)", "NULL", "Ghi chú yêu cầu đặc biệt (nhận sớm, giường phụ, dị ứng)"],
            ["CreatedAt", "DATETIME2", "NOT NULL, DEFAULT GETUTCDATE()", "Thời điểm tạo đơn"]
        ]),
        ("Bảng 3.20: Đặc tả bảng Services và BookingServices (Dịch vụ bổ sung)", [
            ["Services.Id", "INT", "PK, IDENTITY(1,1)", "Mã dịch vụ bổ sung"],
            ["Services.ServiceName", "NVARCHAR(150)", "NOT NULL", "Tên dịch vụ (Đưa đón sân bay, Spa, Ăn sáng, BBQ)"],
            ["Services.Unit", "NVARCHAR(30)", "NOT NULL", "Đơn vị tính (Lần, Người, Giờ, Chai)"],
            ["Services.Price", "DECIMAL(18,2)", "NOT NULL, CHECK >= 0", "Đơn giá niêm yết hiện hành"],
            ["BookingServices.Id", "INT", "PK, IDENTITY(1,1)", "Mã chi tiết sử dụng dịch vụ"],
            ["BookingServices.BookingId", "INT", "FK → Bookings(Id), NOT NULL", "Liên kết đơn đặt phòng sử dụng dịch vụ"],
            ["BookingServices.ServiceId", "INT", "FK → Services(Id), NOT NULL", "Liên kết danh mục dịch vụ"],
            ["BookingServices.Quantity", "INT", "NOT NULL, CHECK > 0", "Số lượng sử dụng"],
            ["BookingServices.UnitPrice", "DECIMAL(18,2)", "NOT NULL", "Đơn giá lưu vết tại thời điểm ghi nhận"],
            ["BookingServices.SubTotal", "DECIMAL(18,2)", "NOT NULL", "Thành tiền (= Quantity × UnitPrice)"]
        ]),
        ("Bảng 3.21: Đặc tả bảng Invoices, Reviews và Promotions", [
            ["Invoices.Id / BookingId", "INT", "PK / UQ FK → Bookings(Id)", "Mỗi đơn đặt phòng ánh xạ 1–1 với một hóa đơn"],
            ["Invoices.InvoiceNumber", "NVARCHAR(35)", "NOT NULL, UNIQUE", "Số hiệu hóa đơn điện tử (VD: INV-2026-000125)"],
            ["Invoices.RoomCharge / ServiceCharge", "DECIMAL(18,2)", "NOT NULL", "Tổng tiền phòng và tổng tiền dịch vụ phát sinh"],
            ["Invoices.DiscountAmount / TaxVAT", "DECIMAL(18,2)", "NOT NULL", "Số tiền giảm giá từ Voucher và thuế giá trị gia tăng"],
            ["Invoices.FinalAmount / PaidStatus", "DECIMAL / NVARCHAR", "NOT NULL", "Số tiền thực thu và trạng thái (Unpaid/DepositPaid/Paid/Refunded)"],
            ["Reviews.Id / HomestayId / UserId", "INT", "PK / FKs", "Đánh giá của khách hàng gắn với BookingId duy nhất"],
            ["Reviews.Rating / Comment", "INT / NVARCHAR(1000)", "CHECK 1..10", "Điểm số 1–10 và nội dung nhận xét"],
            ["Promotions.Code / DiscountPct", "NVARCHAR(30) / DECIMAL", "UNIQUE / 0..100", "Mã voucher (VD: LUXSTAY15), tỷ lệ giảm và thời hạn hiệu lực"]
        ]),
    ]
    for cap, rows in db_tables:
        blocks.append({"type": "table", "caption": cap,
                       "headers": ["Tên cột", "Kiểu dữ liệu", "Ràng buộc", "Mô tả ý nghĩa"], "rows": rows})

    blocks.append({"type": "h3", "text": "3.6.3. Chiến lược đánh chỉ mục (Indexing Strategy)"})
    blocks.append({"type": "p", "text": (
        "Để đảm bảo tốc độ tìm kiếm phòng trống và tổng hợp báo cáo ổn định khi bảng Bookings và Invoices tăng "
        "trưởng qua nhiều năm vận hành, hệ thống thiết lập 4 chỉ mục Non-Clustered trọng yếu:"
    )})
    blocks.append({"type": "bullets", "items": [
        "IX_Homestays_Region_Price_Active trên Homestays(RegionId, IsActive, BasePrice) INCLUDE (Name, RatingAvg, ReviewsCount, ImageUrl): Tăng tốc tối đa truy vấn lọc trang chủ và trang tìm kiếm.",
        "IX_Bookings_Room_DateRange trên Bookings(RoomId, Status, CheckInDate, CheckOutDate): Tăng tốc kiểm tra trùng lịch đặt phòng (overlap check) trong giao dịch Serializable, giảm thời gian giữ khóa xuống mức mili-giây.",
        "IX_Bookings_User_CreatedAt trên Bookings(UserId, CreatedAt DESC): Tăng tốc hiển thị lịch sử đặt phòng cá nhân của khách hàng.",
        "IX_Invoices_PaidStatus_IssuedAt trên Invoices(PaidStatus, IssuedAt) INCLUDE (FinalAmount, RoomCharge, ServiceCharge): Phục vụ báo cáo doanh thu Dashboard không cần quét toàn bảng (Table Scan)."
    ]})

    # 3.7 Class Diagram & UI/UX Design
    blocks.append({"type": "h2", "text": "3.7. Thiết kế lớp và Thiết kế giao diện người dùng (UI/UX)"})
    blocks.append({"type": "h3", "text": "3.7.1. Sơ đồ lớp tầng truy cập dữ liệu (Core.Database)"})
    blocks.append({"type": "p", "text": (
        "Hình 3.9 thể hiện cấu trúc kế thừa và quan hệ sở hữu giữa các Interface và lớp triển khai trong dự án "
        "Core.Database. Thông qua việc lập trình theo giao diện (Program to Interfaces), các Controller trong "
        "homestayweb chỉ phụ thuộc vào IUnitOfWork và các Service Interface, hoàn toàn tách biệt khỏi chi tiết "
        "triển khai cụ thể của Entity Framework Core."
    )})
    blocks.append({"type": "figure", "path": "fig08_class_diagram.png",
                   "caption": "Hình 3.9: Sơ đồ lớp (Class Diagram) tầng Core.Database áp dụng Repository và Unit of Work"})

    blocks.append({"type": "h3", "text": "3.7.2. Quy chuẩn thiết kế và Bộ khung giao diện chức năng (UI/UX Mockups)"})
    blocks.append({"type": "p", "text": (
        "Giao diện hệ thống LuxStay được thiết kế theo ngôn ngữ thẩm mỹ sang trọng (Modern Luxury Minimalism), "
        "tối ưu trải nghiệm người dùng trên cả máy tính và thiết bị di động: nền đen than (#111827) cho thanh điều "
        "hướng và chân trang kết hợp điểm nhấn vàng ánh kim (#d4af37) cho nút kêu gọi hành động (CTA), huy hiệu "
        "vùng miền và biểu tượng thương hiệu. Phông chữ kết hợp Playfair Display (tiêu đề) và Inter (nội dung) "
        "đảm bảo tính thẩm mỹ cao và độ rõ nét tuyệt đối cho tiếng Việt. Toàn bộ 6 màn hình chức năng trọng yếu "
        "của hệ thống được trình bày chi tiết dưới đây."
    )})
    blocks.append({"type": "figure", "path": "fig10_ui_homepage_wireframe.png",
                   "caption": "Khung giao diện Trang chủ và Cổng tìm kiếm nhanh Khách sạn – Homestay LuxStay"})

    blocks.append({"type": "p", "text": (
        "Khi khách hàng chọn một cơ sở lưu trú từ danh sách trang chủ hoặc kết quả tìm kiếm, hệ thống điều hướng "
        "tới màn hình Chi tiết Phòng/Homestay và Biểu mẫu Đặt phòng trực tuyến (Hình tiếp theo). Bố cục chia hai cột: "
        "cột trái trình bày thư viện ảnh, điểm đánh giá xác thực, danh sách tiện nghi dạng thẻ (chips) và danh sách "
        "hạng phòng/phòng trống kèm giá; cột phải là biểu mẫu đặt phòng tích hợp chọn dịch vụ bổ sung, kiểm tra mã "
        "khuyến mãi (Voucher) và bảng tính tự động tiền phòng, giảm giá và thuế GTGT (VAT 8%)."
    )})
    blocks.append({"type": "figure", "path": "fig13_ui_room_detail_booking.png",
                   "caption": "Khung giao diện Chi tiết Phòng/Homestay, Tiện nghi và Biểu mẫu Đặt phòng trực tuyến"})

    blocks.append({"type": "p", "text": (
        "Sau khi đặt phòng thành công, khách hàng theo dõi toàn bộ đơn hàng tại màn hình Lịch sử đặt phòng cá nhân. "
        "Giao diện cung cấp bộ lọc theo trạng thái (Tất cả, Sắp tới, Đã hoàn tất, Đã hủy), cho phép xem hóa đơn điện "
        "tử, gửi yêu cầu hủy phòng trước 48 giờ và gửi đánh giá xếp hạng sao (thang 1–10) kèm nhận xét chi tiết đối "
        "với các đơn đã hoàn tất lưu trú."
    )})
    blocks.append({"type": "figure", "path": "fig15_ui_customer_bookings_review.png",
                   "caption": "Khung giao diện Khách hàng: Lịch sử đặt phòng, Hủy phòng và Đánh giá xếp hạng sao"})

    blocks.append({"type": "p", "text": (
        "Đối với phân hệ vận hành nội bộ, màn hình Quản trị tổng quan (Admin Dashboard) tích hợp thanh điều hướng "
        "chức năng bên trái, 4 thẻ chỉ số KPI trọng yếu (Doanh thu tháng, Công suất phòng, Check-in hôm nay, Điểm "
        "đánh giá trung bình), sơ đồ tình trạng phòng trực quan theo mã màu thời gian thực (Room Rack) và bảng danh "
        "sách đơn đặt phòng gần nhất giúp lễ tân và quản lý kiểm soát toàn bộ cơ sở trên một màn hình duy nhất."
    )})
    blocks.append({"type": "figure", "path": "fig11_ui_admin_dashboard.png",
                   "caption": "Khung giao diện Quản trị (Admin Dashboard) và Sơ đồ phòng trực quan Room Rack"})

    blocks.append({"type": "p", "text": (
        "Tại quầy lễ tân, màn hình nghiệp vụ Check-in / Check-out và Xuất hóa đơn điện tử hiển thị thanh tiến trình "
        "5 bước trạng thái đơn, thông tin đối chiếu CCCD của khách, công cụ ghi nhận nhanh các dịch vụ phát sinh tại "
        "quầy (minibar, giặt ủi, thuê xe, spa) và bản xem trước hóa đơn GTGT điện tử tự động khấu trừ tiền cọc đã trả "
        "cùng hai nút xuất hóa đơn PDF và gửi email trực tiếp cho khách hàng."
    )})
    blocks.append({"type": "figure", "path": "fig14_ui_checkin_checkout_invoice.png",
                   "caption": "Khung giao diện Lễ tân: Check-in / Check-out, Dịch vụ phát sinh và Hóa đơn điện tử"})

    blocks.append({"type": "p", "text": (
        "Cuối cùng, phân hệ Xác thực và Quản lý phân quyền (RBAC) cung cấp giao diện Đăng nhập/Đăng ký an toàn "
        "(Cookie HttpOnly, băm mật khẩu PBKDF2-HMAC-SHA256, chống CSRF) cho tất cả người dùng và bảng quản trị "
        "người dùng cho phép Quản trị viên cấp/thu hồi vai trò (Admin, Host, Staff, Customer) hoặc khóa các tài "
        "khoản vi phạm quy định."
    )})
    blocks.append({"type": "figure", "path": "fig16_ui_login_register_rbac.png",
                   "caption": "Khung giao diện Đăng nhập hệ thống và Quản lý Phân quyền người dùng (RBAC)"})

    return blocks
