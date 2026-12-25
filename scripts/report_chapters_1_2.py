# -*- coding: utf-8 -*-
"""Front Matter, Introduction, Chapter 1, and Chapter 2 content for the LuxStay report."""


def get_front_and_ch1_ch2():
    """Returns a list of structured content blocks for Introduction, Ch1, and Ch2."""
    blocks = []

    # ==================== MỞ ĐẦU ====================
    blocks.append({"type": "chapter", "title": "MỞ ĐẦU"})

    blocks.append({"type": "h2", "text": "1. Lý do chọn đề tài"})
    blocks.append({"type": "p", "text": (
        "Trong bối cảnh nền kinh tế số phát triển mạnh mẽ sau giai đoạn phục hồi du lịch toàn cầu, "
        "ngành dịch vụ lưu trú tại Việt Nam — đặc biệt là phân khúc khách sạn boutique, biệt thự nghỉ dưỡng "
        "và homestay cao cấp — đang chứng kiến tốc độ tăng trưởng vượt bậc. Các điểm đến trọng điểm như "
        "Sa Pa, Hạ Long, Hà Nội, Ninh Bình, Huế, Đà Nẵng, Hội An, Nha Trang, Đà Lạt, Vũng Tàu, Mũi Né, "
        "Cần Thơ, Côn Đảo và Phú Quốc thu hút hàng chục triệu lượt khách nội địa và quốc tế mỗi năm. "
        "Nhu cầu của du khách hiện đại không chỉ dừng lại ở việc tìm một nơi nghỉ qua đêm, mà hướng tới "
        "những trải nghiệm lưu trú mang bản sắc văn hóa địa phương, không gian kiến trúc tinh tế, tiện nghi "
        "đẳng cấp và quy trình đặt phòng nhanh chóng, minh bạch trên môi trường trực tuyến."
    )})
    blocks.append({"type": "p", "text": (
        "Tuy nhiên, qua khảo sát thực tế tại nhiều khách sạn quy mô vừa và nhỏ cũng như các chuỗi homestay "
        "tại Việt Nam, công tác quản lý vận hành hiện vẫn còn nhiều bất cập. Phần lớn cơ sở vẫn sử dụng "
        "phương pháp thủ công như ghi chép sổ sách, quản lý lịch phòng bằng bảng tính Excel rời rạc hoặc "
        "chốt đơn thủ công qua tin nhắn Facebook, Zalo và điện thoại. Cách làm này dẫn đến hàng loạt vấn đề "
        "nghiêm trọng: tình trạng trùng lịch đặt phòng (overbooking) vào mùa cao điểm gây mất uy tín thương hiệu; "
        "sai sót khi tính tiền phòng kết hợp phụ thu, dịch vụ phát sinh và mã khuyến mãi; khó theo dõi trạng thái "
        "dọn dẹp buồng phòng theo thời gian thực; và đặc biệt là chủ cơ sở thiếu các báo cáo thống kê trực quan "
        "về công suất phòng, doanh thu theo khu vực và phản hồi của khách hàng để đưa ra quyết định kinh doanh kịp thời."
    )})
    blocks.append({"type": "p", "text": (
        "Mặt khác, các phần mềm quản lý khách sạn (Property Management System – PMS) thương mại trên thị trường "
        "thường có chi phí thuê bao hàng tháng cao, kiến trúc đóng khó tùy biến theo đặc thù kết hợp giữa "
        "khách sạn truyền thống (quản lý theo hạng phòng và số phòng) với mô hình homestay/villa nguyên căn. "
        "Xuất phát từ nhu cầu thực tiễn đó và kế thừa nền tảng mã nguồn ban đầu của dự án HOMETSAY-LUXURY "
        "(thương hiệu LuxStay), đề tài “Xây dựng Hệ thống Quản lý Khách sạn và Homestay LuxStay trên nền tảng "
        "ASP.NET Core MVC và SQL Server” được lựa chọn nhằm thiết kế và triển khai một giải pháp phần mềm "
        "web toàn diện, hiện đại, chuẩn kiến trúc phân tầng và có khả năng mở rộng lâu dài."
    )})

    blocks.append({"type": "h2", "text": "2. Mục tiêu của đề tài"})
    blocks.append({"type": "p", "text": (
        "Mục tiêu tổng quát của đề tài là phân tích, thiết kế và xây dựng hoàn chỉnh một hệ thống quản lý "
        "khách sạn và homestay trực tuyến đáp ứng đồng thời hai nhóm đối tượng chính: khách hàng tìm kiếm "
        "và đặt phòng trực tuyến, cùng đội ngũ lễ tân, chủ cơ sở và quản trị viên vận hành hệ thống. "
        "Các mục tiêu cụ thể bao gồm:"
    )})
    blocks.append({"type": "bullets", "items": [
        "Nghiên cứu và làm chủ hệ sinh thái công nghệ .NET 8.0, ASP.NET Core MVC, Entity Framework Core 8.0 (Code-First) và Microsoft SQL Server.",
        "Áp dụng bài bản các mẫu thiết kế phần mềm hiện đại gồm Repository Pattern, Generic Repository, Unit of Work Pattern và Dependency Injection (DI) để tách biệt rõ ràng giữa tầng giao diện (homestayweb) và tầng truy cập dữ liệu (Core.Database).",
        "Xây dựng cơ sở dữ liệu quan hệ chuẩn hóa đạt dạng chuẩn 3NF (LuxStayDb) với 12 bảng dữ liệu cốt lõi và mở rộng, đảm bảo toàn vẹn tham chiếu và hỗ trợ giao dịch ACID chống trùng lịch đặt phòng.",
        "Thiết kế giao diện người dùng (UI/UX) sang trọng, hiện đại, tương thích đa thiết bị (Responsive) bằng Bootstrap 5.3, Font Awesome 6 và bảng màu Luxury Dark & Gold (#d4af37) kế thừa trực tiếp từ đồ án HOMETSAY-LUXURY.",
        "Triển khai đầy đủ chu trình nghiệp vụ lưu trú khép kín: Tìm kiếm/lọc đa tiêu chí theo 3 miền Bắc – Trung – Nam, Đặt phòng trực tuyến, Áp dụng voucher, Xác nhận đơn, Check-in/Check-out, Quản lý tình trạng phòng, Dịch vụ phát sinh, Xuất hóa đơn, Đánh giá sao và Dashboard thống kê doanh thu.",
        "Thực hiện kiểm thử chức năng, kiểm thử bảo mật cơ bản (RBAC, CSRF, XSS, SQL Injection) và kiểm thử tải để đánh giá độ ổn định của hệ thống."
    ]})

    blocks.append({"type": "h2", "text": "3. Đối tượng và phạm vi nghiên cứu"})
    blocks.append({"type": "p", "text": (
        "Đối tượng nghiên cứu của đề tài là quy trình nghiệp vụ quản lý đặt phòng, vận hành buồng phòng, "
        "quản lý dịch vụ bổ sung, thanh toán hóa đơn, chăm sóc khách hàng và phân tích doanh thu tại các "
        "cơ sở khách sạn boutique và hệ thống homestay nghỉ dưỡng cao cấp tại Việt Nam; đồng thời nghiên cứu "
        "các kỹ thuật thiết kế kiến trúc phần mềm Web trên nền tảng ASP.NET Core MVC."
    )})
    blocks.append({"type": "p", "text": (
        "Phạm vi của đề tài tập trung vào các khía cạnh sau:"
    )})
    blocks.append({"type": "bullets", "items": [
        "Phạm vi nghiệp vụ: Bao phủ toàn bộ vòng đời đặt phòng và lưu trú của khách hàng (tìm kiếm, đặt phòng, hủy phòng, nhận phòng, sử dụng dịch vụ, trả phòng, thanh toán, đánh giá) và công tác quản trị (quản lý danh mục cơ sở lưu trú, hạng phòng, số phòng, khu vực, tiện nghi, khuyến mãi, tài khoản phân quyền và báo cáo thống kê).",
        "Phạm vi dữ liệu: Quản lý danh mục 30 cơ sở homestay và khách sạn tiêu biểu trải dài 3 miền Bắc – Trung – Nam của hệ thống LuxStay cùng dữ liệu giao dịch mô phỏng cho năm 2026.",
        "Phạm vi kỹ thuật: Ứng dụng Web đa tầng chạy trên .NET 8.0, lưu trữ trên Microsoft SQL Server (LocalDB/SQL Server Express/Enterprise). Các tính năng tích hợp cổng thanh toán ngân hàng thực tế (VNPay/MoMo production) và đồng bộ hai chiều với OTA quốc tế (Booking.com/Airbnb) được thiết kế sẵn giao diện mở rộng (interface) và mô phỏng ở mức sandbox trong phạm vi đồ án."
    ]})

    blocks.append({"type": "h2", "text": "4. Phương pháp nghiên cứu"})
    blocks.append({"type": "bullets", "items": [
        "Phương pháp khảo sát thực tế và thu thập yêu cầu: Nghiên cứu quy trình lễ tân, đặt phòng, quản lý buồng phòng thực tế và phân tích các nền tảng lưu trú hàng đầu như Airbnb, Booking.com, EzCloud và KiotViet Hotel để rút ra bộ tính năng chuẩn.",
        "Phương pháp phân tích thiết kế hướng đối tượng (OOAD) với chuẩn UML 2.5: Mô hình hóa hệ thống thông qua sơ đồ Use Case, sơ đồ hoạt động (Activity Diagram), sơ đồ tuần tự (Sequence Diagram), sơ đồ trạng thái (State Machine), sơ đồ lớp (Class Diagram) và sơ đồ thực thể kết hợp (ERD).",
        "Phương pháp phát triển lặp tăng trưởng (Iterative & Incremental Development): Khởi tạo từ khung dự án HOMETSAY-LUXURY (Core.Database và homestayweb), từng bước hoàn thiện tầng dữ liệu, tầng nghiệp vụ, tầng giao diện và tiến hành kiểm thử hồi quy sau mỗi giai đoạn.",
        "Phương pháp thực nghiệm và kiểm thử phần mềm: Xây dựng bộ kịch bản kiểm thử hộp đen (Black-box Testing), kiểm thử giao dịch đồng thời và đo lường hiệu năng truy vấn trên cơ sở dữ liệu mẫu."
    ]})

    blocks.append({"type": "h2", "text": "5. Bố cục của báo cáo"})
    blocks.append({"type": "p", "text": (
        "Ngoài phần Mở đầu, Danh mục, Tài liệu tham khảo và Phụ lục, nội dung chính của báo cáo được "
        "tổ chức thành 6 chương có tính kế thừa chặt chẽ:"
    )})
    blocks.append({"type": "bullets", "items": [
        "Chương 1 — Tổng quan về đề tài và khảo sát hiện trạng: Trình bày bối cảnh ngành lưu trú, phân tích quy trình thực tế, hạn chế của cách làm truyền thống, so sánh các hệ thống hiện có và đề xuất giải pháp LuxStay.",
        "Chương 2 — Cơ sở lý thuyết và công nghệ sử dụng: Hệ thống hóa nền tảng lý thuyết về .NET 8, ASP.NET Core MVC, EF Core Code-First, SQL Server, các mẫu thiết kế Repository/Unit of Work, giao diện Bootstrap 5 và an toàn thông tin ứng dụng Web.",
        "Chương 3 — Phân tích và thiết kế hệ thống: Đặc tả yêu cầu chức năng và phi chức năng, sơ đồ Use Case kèm bảng đặc tả chi tiết, sơ đồ động (Activity, Sequence, State), kiến trúc hệ thống, thiết kế CSDL 12 bảng chuẩn 3NF, sơ đồ lớp và thiết kế giao diện UI/UX.",
        "Chương 4 — Xây dựng và triển khai hệ thống: Trình bày cấu trúc Solution, cài đặt chi tiết tầng Core.Database, tầng nghiệp vụ chống trùng lịch và tính giá, Controllers/Views, bảo mật và hướng dẫn cài đặt triển khai.",
        "Chương 5 — Kiểm thử và đánh giá hệ thống: Thiết kế kế hoạch kiểm thử, bộ 20 kịch bản Test Case chi tiết, kết quả kiểm thử tải (Load Test) và đánh giá mức độ đáp ứng mục tiêu.",
        "Chương 6 — Kết luận và hướng phát triển: Tổng kết kết quả đạt được, chỉ ra những hạn chế còn tồn tại và đề xuất lộ trình nâng cấp hệ thống trong tương lai."
    ]})

    # ==================== CHƯƠNG 1 ====================
    blocks.append({"type": "chapter", "title": "CHƯƠNG 1: TỔNG QUAN VỀ ĐỀ TÀI VÀ KHẢO SÁT HIỆN TRẠNG"})

    blocks.append({"type": "h2", "text": "1.1. Bối cảnh thị trường du lịch và lưu trú Khách sạn – Homestay tại Việt Nam"})
    blocks.append({"type": "p", "text": (
        "Du lịch được xác định là một trong những ngành kinh tế mũi nhọn của Việt Nam trong chiến lược phát triển "
        "giai đoạn 2025–2030. Cùng với sự mở rộng mạnh mẽ của hạ tầng giao thông hàng không, đường cao tốc và "
        "chính sách thị thực điện tử (e-Visa) thông thoáng, lượng khách du lịch nội địa và quốc tế tăng trưởng "
        "ổn định qua từng năm. Song hành với đà tăng trưởng này là sự chuyển dịch rõ rệt trong hành vi lựa chọn "
        "cơ sở lưu trú của du khách."
    )})
    blocks.append({"type": "p", "text": (
        "Nếu như trước đây khách du lịch chủ yếu tập trung vào các khách sạn truyền thống theo tiêu chuẩn sao "
        "tại trung tâm đô thị, thì hiện nay mô hình kết hợp giữa Khách sạn Boutique (quy mô 10–50 phòng, thiết kế "
        "cá tính, dịch vụ cá nhân hóa) và Homestay/Villa nghỉ dưỡng (căn nhà gỗ, biệt thự hồ bơi, nhà sàn cải tiến "
        "gắn liền với cảnh quan thiên nhiên) đã trở thành xu hướng chủ đạo. Đặc biệt, nhóm khách hàng trẻ (Gen Z, "
        "Millennials) và các gia đình có thu nhập trung bình – khá ưu tiên những không gian nghỉ dưỡng có tính "
        "thẩm mỹ cao, tiện nghi đầy đủ (hồ bơi vô cực, spa, ẩm thực địa phương) và khả năng đặt phòng trực tuyến "
        "tức thì trên điện thoại hoặc máy tính."
    )})
    blocks.append({"type": "p", "text": (
        "Tại Việt Nam, bản đồ phân bố các cơ sở khách sạn boutique và homestay cao cấp trải đều theo 3 vùng miền "
        "đặc trưng với tính mùa vụ khác nhau rõ rệt:"
    )})
    blocks.append({"type": "bullets", "items": [
        "Khu vực Miền Bắc (Sa Pa, Mộc Châu, Y Tý, Hà Nội, Tam Đảo, Ba Vì, Cúc Phương, Pù Luông, Vịnh Hạ Long): Thế mạnh về du lịch sinh thái núi rừng, săn mây, ruộng bậc thang và du lịch di sản phố cổ; cao điểm vào mùa thu – đông (tháng 9 đến tháng 3) và các kỳ nghỉ lễ.",
        "Khu vực Miền Trung (Huế, Đà Nẵng, Hội An, Nha Trang): Hội tụ du lịch di sản văn hóa thế giới kết hợp nghỉ dưỡng biển cao cấp; lượng khách quốc tế lớn và cao điểm kéo dài từ tháng 4 đến tháng 8.",
        "Khu vực Miền Nam & Tây Nguyên (Đà Lạt, Bảo Lộc, Tuyền Lâm, Tà Đùng, Vũng Tàu, Mũi Né, Cần Thơ, Côn Đảo, Phú Quốc): Khí hậu ôn hòa quanh năm hoặc nắng ấm biển đảo; nhu cầu nghỉ dưỡng cuối tuần (staycation) từ khu vực TP. Hồ Chí Minh và Đông Nam Bộ luôn duy trì ở mức cao."
    ]})
    blocks.append({"type": "p", "text": (
        "Sự đa dạng về loại hình cơ sở (từ phòng đơn khách sạn cho tới biệt thự nguyên căn), biến động giá theo "
        "mùa vụ – cuối tuần và phân bố địa lý rộng khắp đặt ra bài toán chuyển đổi số cấp thiết cho các chủ đầu tư "
        "và đơn vị vận hành chuỗi lưu trú. Một hệ thống quản lý tập trung không chỉ giúp tối ưu hóa công suất phòng "
        "(Occupancy Rate) mà còn nâng cao doanh thu bình quân trên mỗi phòng sẵn có (RevPAR) và chuẩn hóa chất lượng "
        "dịch vụ trên toàn hệ thống."
    )})

    blocks.append({"type": "h2", "text": "1.2. Khảo sát quy trình nghiệp vụ thực tế tại các cơ sở lưu trú"})
    blocks.append({"type": "p", "text": (
        "Để thiết kế hệ thống bám sát nhu cầu vận hành thực tế, nhóm nghiên cứu đã tiến hành khảo sát quy trình "
        "làm việc điển hình tại các cơ sở khách sạn nhỏ và chuỗi homestay nghỉ dưỡng (quy mô từ 5 đến 40 phòng/căn). "
        "Nhìn chung, vòng đời nghiệp vụ vận hành lưu trú gồm 6 giai đoạn cốt lõi liên kết chặt chẽ với nhau:"
    )})
    blocks.append({"type": "table", "caption": "Bảng 1.1: Tổng hợp các giai đoạn nghiệp vụ cốt lõi tại cơ sở Khách sạn & Homestay",
                   "headers": ["STT", "Giai đoạn nghiệp vụ", "Bộ phận phụ trách", "Mô tả hoạt động chi tiết", "Dữ liệu phát sinh"],
                   "rows": [
                       ["1", "Quản lý danh mục & Thiết lập giá", "Quản trị viên / Chủ cơ sở", "Khai báo thông tin cơ sở, khu vực, hạng phòng, danh sách phòng, tiện nghi đi kèm, giá ngày thường/cuối tuần và chính sách khuyến mãi.", "Hồ sơ cơ sở, bảng giá, ảnh phòng, voucher"],
                       ["2", "Tiếp nhận yêu cầu & Đặt phòng", "Khách hàng / Lễ tân", "Khách tìm kiếm phòng trống theo ngày nhận – trả và số người; hệ thống kiểm tra lịch trống, tính tổng tiền tạm tính và tạo mã đặt phòng.", "Đơn đặt phòng (Booking), tiền đặt cọc"],
                       ["3", "Xác nhận & Giữ phòng", "Lễ tân / Hệ thống", "Kiểm tra thanh toán cọc hoặc phê duyệt đơn; chuyển trạng thái đơn sang Confirmed và khóa lịch phòng tránh trùng lặp.", "Trạng thái đơn, thông báo xác nhận"],
                       ["4", "Nhận phòng (Check-in)", "Lễ tân", "Đón khách, đối chiếu thông tin CCCD/Hộ chiếu, bàn giao chìa khóa/thẻ phòng, chuyển trạng thái phòng sang Occupied.", "Thời gian Check-in thực tế, thông tin lưu trú"],
                       ["5", "Phục vụ lưu trú & Dịch vụ bổ sung", "Lễ tân / Buồng phòng", "Ghi nhận các dịch vụ phát sinh như ăn sáng, spa, đưa đón sân bay, thuê xe máy, minibar, phụ thu thêm người hoặc nhận phòng sớm.", "Chi tiết dịch vụ phát sinh (BookingServices)"],
                       ["6", "Trả phòng (Check-out) & Báo cáo", "Lễ tân / Quản lý", "Kiểm tra phòng, tổng hợp hóa đơn tiền phòng + dịch vụ + VAT - giảm giá, thu tiền, chuyển phòng sang Cleaning, mời khách đánh giá và tổng hợp báo cáo.", "Hóa đơn (Invoice), đánh giá (Review), báo cáo doanh thu"]
                   ]})
    blocks.append({"type": "p", "text": (
        "Bên cạnh quy trình tuyến tính trên, thực tế vận hành còn phát sinh nhiều tình huống ngoại lệ phức tạp "
        "đòi hỏi phần mềm phải xử lý linh hoạt: khách yêu cầu thay đổi ngày nhận/trả phòng, khách hủy phòng trước "
        "thời hạn (hoàn 100% hoặc phạt 50% theo chính sách), khách đặt nhưng không đến (No-Show), khách trả phòng "
        "muộn phát sinh phụ thu theo giờ, hoặc phòng gặp sự cố kỹ thuật (máy lạnh, đường nước) cần chuyển sang trạng "
        "thái bảo trì (Maintenance) và điều phối đổi sang phòng tương đương cho khách."
    )})

    blocks.append({"type": "h2", "text": "1.3. Phân tích những hạn chế của phương thức quản lý truyền thống"})
    blocks.append({"type": "p", "text": (
        "Hiện nay, nhiều chủ homestay và khách sạn quy mô nhỏ vẫn dựa vào sổ ghi chép giấy, tệp Excel lưu trên "
        "máy tính quầy lễ tân kết hợp trao đổi qua Zalo/Messenger. Khi lượng khách và số lượng cơ sở tăng lên, "
        "phương thức quản lý thủ công bộc lộ 6 hạn chế mang tính hệ thống sau đây:"
    )})
    blocks.append({"type": "bullets", "items": [
        "Nguy cơ trùng lịch đặt phòng (Overbooking) rất cao: Khi hai nhân viên hoặc khách hàng đặt cùng một căn homestay qua các kênh khác nhau mà không có cơ chế kiểm tra và khóa giao dịch tập trung, việc bán trùng phòng là điều khó tránh khỏi, trực tiếp làm giảm uy tín và phát sinh chi phí đền bù.",
        "Sai sót trong tính toán công nợ và hóa đơn: Việc cộng dồn thủ công số đêm lưu trú, giá cuối tuần, dịch vụ phát sinh (spa, minibar, đưa đón), mã giảm giá và thuế VAT dễ gây nhầm lẫn, kéo dài thời gian làm thủ tục trả phòng (Check-out) cho khách.",
        "Thiếu minh bạch và khó kiểm soát thất thoát: Quản lý bằng Excel rời rạc không lưu vết lịch sử chỉnh sửa (Audit Trail), khiến chủ cơ sở khó phát hiện các trường hợp lễ tân thu tiền không nhập sổ, tự ý giảm giá hoặc bỏ sót hóa đơn dịch vụ bổ sung.",
        "Mất đồng bộ giữa bộ phận lễ tân và buồng phòng (Housekeeping): Lễ tân thường phải gọi điện hoặc nhắn tin hỏi nhân viên dọn phòng xem phòng đã sạch để giao cho khách mới hay chưa, gây chậm trễ trong khung giờ cao điểm Check-in (14:00).",
        "Trải nghiệm khách hàng chưa chuyên nghiệp: Khách hàng không thể tự tra cứu tình trạng phòng trống theo thời gian thực, không nhận được mã đặt phòng chuẩn hóa và hóa đơn điện tử rõ ràng, làm giảm tỷ lệ chuyển đổi (Conversion Rate) từ khách ghé thăm thành khách đặt phòng.",
        "Khó khăn trong tổng hợp báo cáo kinh doanh: Cuối tháng, chủ cơ sở phải mất hàng giờ cộng tay từng bảng tính để biết tỷ lệ lấp đầy phòng, khu vực nào bán chạy nhất, hay điểm đánh giá trung bình của từng homestay đang tăng hay giảm."
    ]})

    blocks.append({"type": "h2", "text": "1.4. Khảo sát và đánh giá các hệ thống hiện có trên thị trường"})
    blocks.append({"type": "p", "text": (
        "Trước khi thiết kế giải pháp LuxStay, nhóm thực hiện đã khảo sát 4 hệ thống tiêu biểu đang được sử dụng "
        "phổ biến tại Việt Nam, đại diện cho hai nhóm: Sàn đặt phòng trực tuyến (OTA – Online Travel Agency) như "
        "Airbnb, Booking.com và Phần mềm quản lý khách sạn (PMS) như EzCloud, KiotViet Hotel."
    )})
    blocks.append({"type": "table", "caption": "Bảng 1.2: So sánh các nền tảng quản lý và đặt phòng lưu trú phổ biến với giải pháp đề xuất LuxStay",
                   "headers": ["Tiêu chí đánh giá", "Airbnb / Booking.com (OTA)", "EzCloud Hotel (PMS)", "KiotViet Hotel (PMS)", "LuxStay (Giải pháp đề xuất)"],
                   "rows": [
                       ["Mô hình chính", "Sàn trung gian đặt phòng toàn cầu", "Phần mềm quản trị vận hành khách sạn chuyên sâu", "Phần mềm quản lý lưu trú cho cơ sở nhỏ", "Hệ thống tích hợp Website đặt phòng trực tiếp + PMS quản trị"],
                       ["Phí hoa hồng / Chi phí duy trì", "Cao (15% – 20% mỗi đơn đặt phòng)", "Thuê bao định kỳ theo số lượng phòng", "Thuê bao định kỳ theo gói tính năng", "0% hoa hồng bán trực tiếp; tự chủ mã nguồn & hạ tầng"],
                       ["Hỗ trợ đồng thời Khách sạn & Homestay", "Tốt, nhưng tách biệt quy trình quản trị nội bộ", "Mạnh về Khách sạn, ít tối ưu cho đặt trực tiếp Homestay", "Cơ bản, hạn chế giao diện thương hiệu riêng", "Thiết kế hợp nhất: Quản lý cơ sở -> Hạng phòng -> Phòng/Căn"],
                       ["Giao diện thương hiệu riêng (Direct Booking)", "Không (hiển thị chung hàng nghìn đối thủ)", "Phải mua thêm module Booking Engine riêng", "Hạn chế khả năng tùy biến giao diện", "Tích hợp sẵn giao diện Luxury Web mang bản sắc riêng"],
                       ["Chống trùng lịch (Overbooking)", "Tốt trên nội bộ sàn", "Tốt (qua khóa lịch PMS)", "Tốt ở mức cơ bản", "Xử lý chặt bằng Transaction Serializable trên SQL Server"],
                       ["Quản lý dịch vụ phát sinh & Hóa đơn", "Không hỗ trợ nghiệp vụ tại quầy", "Đầy đủ (Minibar, Spa, VAT)", "Khá đầy đủ cho quy mô nhỏ", "Đầy đủ: Services, BookingServices, Voucher, Invoices"],
                       ["Khả năng tùy biến & Mở rộng mã nguồn", "Không thể tùy biến", "Mã nguồn đóng (SaaS)", "Mã nguồn đóng (SaaS)", "Kiến trúc mở .NET 8, Repository + Unit of Work dễ mở rộng"]
                   ]})
    blocks.append({"type": "p", "text": (
        "Từ Bảng 1.2 có thể nhận thấy một khoảng trống rõ rệt trên thị trường: các sàn OTA mang lại lưu lượng "
        "khách hàng lớn nhưng thu phí hoa hồng cao (15–20%) và không cung cấp công cụ vận hành tại quầy; trong khi "
        "các phần mềm PMS dạng SaaS lại đóng mã nguồn và đòi hỏi chi phí thuê bao lâu dài cùng phụ phí nếu muốn "
        "xây dựng website bán phòng trực tiếp mang thương hiệu riêng. Do đó, việc xây dựng hệ thống LuxStay tích "
        "hợp cả Cổng đặt phòng trực tiếp (Direct Booking Website) và Phân hệ quản trị vận hành (PMS Dashboard) "
        "trên cùng một cơ sở dữ liệu thống nhất mang lại giá trị thực tiễn cao."
    )})

    blocks.append({"type": "h2", "text": "1.5. Đề xuất giải pháp và mục tiêu hệ thống LuxStay"})
    blocks.append({"type": "p", "text": (
        "Kế thừa trực tiếp nền tảng định vị thương hiệu và giao diện sang trọng của đồ án HOMETSAY-LUXURY "
        "(solution homestayweb.sln với tên thương hiệu LuxStay và cơ sở dữ liệu LuxStayDb), giải pháp đề xuất "
        "được phát triển thành một hệ thống Quản lý Khách sạn & Homestay hợp nhất với 4 trụ cột chính:"
    )})
    blocks.append({"type": "bullets", "items": [
        "Trụ cột 1 — Trải nghiệm tìm kiếm và đặt phòng đẳng cấp (Customer Portal): Giao diện tối giản sang trọng tông màu đen – vàng ánh kim (#d4af37), trình diễn trực quan 30+ cơ sở nghỉ dưỡng khắp 3 miền Bắc – Trung – Nam, bộ lọc thông minh theo khu vực, khoảng giá, ngày trống, số khách và tiện nghi.",
        "Trụ cột 2 — Vận hành khách sạn & homestay chuẩn hóa (Operations PMS): Sơ đồ phòng trực quan (Room Rack) theo thời gian thực, quy trình duyệt đơn – Check-in – ghi nhận dịch vụ bổ sung – Check-out khép kín, tự động chuyển trạng thái buồng phòng sang Cleaning sau khi trả phòng.",
        "Trụ cột 3 — Toàn vẹn dữ liệu & Kiến trúc phần mềm bền vững (Clean Modular Architecture): Tách biệt hoàn toàn dự án lõi dữ liệu Core.Database khỏi dự án Web homestayweb; áp dụng EF Core 8, Generic Repository, Unit of Work và SQL Server Transaction để loại bỏ hoàn toàn rủi ro trùng lịch.",
        "Trụ cột 4 — Quản trị thông minh dựa trên dữ liệu (Analytics & Governance): Hệ thống phân quyền 4 vai trò (Guest, Customer, Staff/Host, Admin), quản trị mã khuyến mãi, kiểm duyệt đánh giá thực từ khách đã lưu trú và bảng điều khiển thống kê doanh thu, công suất phòng theo tháng và khu vực."
    ]})

    # ==================== CHƯƠNG 2 ====================
    blocks.append({"type": "chapter", "title": "CHƯƠNG 2: CƠ SỞ LÝ THUYẾT VÀ CÔNG NGHỆ SỬ DỤNG"})

    blocks.append({"type": "h2", "text": "2.1. Tổng quan nền tảng .NET 8.0 và ASP.NET Core MVC"})
    blocks.append({"type": "p", "text": (
        ".NET 8.0 là phiên bản Hỗ trợ dài hạn (Long-Term Support – LTS) của nền tảng phát triển phần mềm mã nguồn "
        "mở, đa nền tảng do Microsoft phát triển. So với các thế hệ .NET Framework truyền thống chỉ chạy trên Windows, "
        ".NET 8.0 vận hành mượt mà trên cả Windows, Linux và macOS, đồng thời mang lại bước nhảy vọt về hiệu năng "
        "nhờ trình biên dịch JIT cải tiến (Dynamic PGO), quản lý bộ nhớ tối ưu (Garbage Collector thế hệ mới) và "
        "máy chủ web tích hợp Kestrel có khả năng xử lý hàng trăm nghìn yêu cầu mỗi giây."
    )})
    blocks.append({"type": "p", "text": (
        "ASP.NET Core MVC là framework xây dựng ứng dụng web theo mẫu kiến trúc Model – View – Controller trên nền "
        ".NET 8.0. Trong dự án LuxStay (homestayweb), mô hình MVC giúp phân tách rạch ròi ba mối quan tâm cốt lõi "
        "(Separation of Concerns):"
    )})
    blocks.append({"type": "bullets", "items": [
        "Model: Đại diện cho dữ liệu miền nghiệp vụ (Entity Models trong Core.Database) và các đối tượng truyền tải dữ liệu hiển thị (ViewModels / DTOs) cùng các luật kiểm tra hợp lệ (Data Annotations Validation).",
        "View: Sử dụng Razor View Engine (.cshtml) kết hợp mã HTML5 và cú pháp C# nhúng (@Model, @foreach, Tag Helpers như asp-controller, asp-action, asp-for) để kết xuất trang web động an toàn, tự động mã hóa HTML nhằm phòng chống tấn công XSS.",
        "Controller: Tiếp nhận yêu cầu HTTP thông qua cơ chế Routing, điều phối gọi các dịch vụ nghiệp vụ hoặc Unit of Work thông qua Dependency Injection, xử lý trạng thái và trả về kết quả (ViewResult, RedirectToActionResult, JsonResult)."
    ]})
    blocks.append({"type": "p", "text": (
        "Một điểm mạnh đặc trưng của ASP.NET Core là đường ống xử lý yêu cầu (HTTP Request Pipeline) dựa trên "
        "Middleware và bộ chứa Dependency Injection (DI Container) tích hợp sẵn. Trong tệp Program.cs của LuxStay, "
        "các thành phần như UseExceptionHandler, UseHsts, UseHttpsRedirection, UseStaticFiles, UseRouting, "
        "UseAuthentication và UseAuthorization được sắp xếp theo đúng thứ tự xử lý. Đồng thời, DI Container quản lý "
        "vòng đời dịch vụ với 3 phạm vi chuẩn: Transient (tạo mới mỗi lần yêu cầu), Scoped (tạo một thể hiện duy "
        "nhất cho mỗi HTTP Request — phù hợp nhất cho ApplicationDbContext và IUnitOfWork), và Singleton (tạo duy "
        "nhất một lần trong suốt vòng đời ứng dụng)."
    )})

    blocks.append({"type": "h2", "text": "2.2. Entity Framework Core 8.0 và phương pháp tiếp cận Code-First"})
    blocks.append({"type": "p", "text": (
        "Entity Framework Core (EF Core) 8.0 là thư viện ánh xạ hướng đối tượng – quan hệ (ORM – Object-Relational "
        "Mapper) hiện đại, nhẹ và mở rộng cao dành cho .NET. Thay vì viết thủ công hàng trăm câu lệnh SQL rời rạc "
        "với ADO.NET dễ gây lỗi chính tả và khó bảo trì, lập trình viên làm việc trực tiếp với các đối tượng C# "
        "mạnh kiểu (strongly-typed) và biểu thức truy vấn LINQ (Language Integrated Query)."
    )})
    blocks.append({"type": "p", "text": (
        "Hệ thống LuxStay áp dụng phương pháp tiếp cận Code-First với các cơ chế kỹ thuật trọng tâm sau:"
    )})
    blocks.append({"type": "bullets", "items": [
        "DbContext và DbSet<T>: Lớp ApplicationDbContext kế thừa DbContext đóng vai trò cầu nối giữa ứng dụng và cơ sở dữ liệu LuxStayDb, quản lý kết nối, bộ theo dõi thay đổi (Change Tracker) và ánh xạ từng lớp Entity thành một bảng qua thuộc tính DbSet<T>.",
        "Cấu hình lược đồ bằng Data Annotations kết hợp Fluent API: Data Annotations ([Key], [Required], [MaxLength], [Range]) được dùng cho các quy tắc xác thực cơ bản; trong khi Fluent API trong phương thức OnModelCreating cho phép cấu hình tinh vi khóa chính tổng hợp (HomestayAmenity), độ chính xác kiểu tiền tệ decimal(18,2), hành vi xóa khóa ngoại (DeleteBehavior.Restrict/Cascade) và chỉ mục duy nhất (HasIndex().IsUnique()).",
        "EF Core Migrations: Tự động sinh mã nguồn C# mô tả sự thay đổi lược đồ CSDL qua từng phiên bản (dotnet ef migrations add / database update), giúp đồng bộ cấu trúc bảng giữa các thành viên nhóm phát triển và môi trường triển khai một cách nhất quán.",
        "Tối ưu hóa truy vấn đọc và nạp dữ liệu liên quan: Sử dụng Eager Loading (.Include() / .ThenInclude()) để tránh bài toán N+1 Query khi lấy danh sách Homestay kèm Region và Amenities; kết hợp .AsNoTracking() cho các truy vấn chỉ đọc giúp giảm đáng kể chi phí bộ nhớ và thời gian xử lý của Change Tracker."
    ]})

    blocks.append({"type": "h2", "text": "2.3. Hệ quản trị cơ sở dữ liệu Microsoft SQL Server"})
    blocks.append({"type": "p", "text": (
        "Microsoft SQL Server là hệ quản trị cơ sở dữ liệu quan hệ (RDBMS) cấp doanh nghiệp có độ tương thích tự "
        "nhiên cao nhất với hệ sinh thái .NET thông qua provider Microsoft.EntityFrameworkCore.SqlServer. Trong "
        "bài toán quản lý khách sạn và homestay, tính chính xác của dữ liệu đặt phòng và tài chính là yếu tố sống "
        "còn, do đó SQL Server được lựa chọn nhờ các đặc tính nền tảng:"
    )})
    blocks.append({"type": "bullets", "items": [
        "Đảm bảo nghiêm ngặt thuộc tính giao dịch ACID (Atomicity – Tính nguyên tử, Consistency – Tính nhất quán, Isolation – Tính cô lập, Durability – Tính bền vững): Khi tạo đơn đặt phòng kèm hóa đơn và cập nhật mã khuyến mãi, toàn bộ thao tác phải cùng thành công hoặc cùng hoàn tác (Rollback) nếu có lỗi.",
        "Hỗ trợ đa mức cô lập giao dịch (Transaction Isolation Levels): Đặc biệt mức Serializable hoặc khóa bi quan (UPDLOCK/HOLDLOCK) giúp ngăn chặn hoàn toàn hiện tượng Race Condition (hai khách hàng đặt cùng một phòng trong cùng một mili-giây).",
        "Hệ thống chỉ mục (Clustered & Non-Clustered Indexes) và tối ưu hóa truy vấn (Query Optimizer): Tăng tốc độ tìm kiếm phòng trống theo ngày (CheckInDate, CheckOutDate), lọc theo RegionId và khoảng giá ngay cả khi dữ liệu tăng lên hàng trăm nghìn bản ghi.",
        "Ràng buộc toàn vẹn ở mức CSDL: Primary Key, Foreign Key, Unique Constraint (Email, BookingCode, InvoiceNumber), Check Constraint (CheckOutDate > CheckInDate, Rating BETWEEN 1 AND 10)."
    ]})

    blocks.append({"type": "h2", "text": "2.4. Các mẫu thiết kế kiến trúc phần mềm áp dụng"})
    blocks.append({"type": "p", "text": (
        "Để tránh tình trạng mã nguồn truy vấn CSDL bị phân tán trực tiếp trong các Controller (gây khó bảo trì, "
        "khó tái sử dụng và không thể viết Unit Test độc lập), hệ thống LuxStay triển khai kết hợp ba mẫu thiết kế "
        "kinh điển trong kiến trúc doanh nghiệp: Generic Repository, Specialized Repository và Unit of Work."
    )})
    blocks.append({"type": "table", "caption": "Bảng 2.1: Vai trò và lợi ích của các mẫu thiết kế kiến trúc áp dụng trong LuxStay",
                   "headers": ["Mẫu thiết kế", "Thành phần trong Core.Database", "Vai trò cốt lõi", "Lợi ích mang lại"],
                   "rows": [
                       ["Generic Repository", "IRepository<T>, Repository<T>", "Đóng gói các thao tác CRUD dùng chung (GetById, GetAll, Find, Add, Update, Remove) cho mọi thực thể.", "Loại bỏ mã lặp lại (boilerplate), chuẩn hóa cách truy xuất dữ liệu."],
                       ["Specialized Repository", "IHomestayRepository, IRegionRepository, IBookingRepository", "Kế thừa IRepository<T> và bổ sung các truy vấn đặc thù miền nghiệp vụ (tìm phòng trống, lọc tiện nghi, thống kê).", "Tập trung hóa các truy vấn LINQ phức tạp tại một nơi dễ tối ưu."],
                       ["Unit of Work", "IUnitOfWork, UnitOfWork", "Điều phối nhiều Repository dùng chung một thể hiện ApplicationDbContext và cung cấp SaveChangesAsync / Transaction.", "Đảm bảo toàn vẹn giao dịch liên bảng (VD: Booking + Invoice + Promotion)."],
                       ["Dependency Injection", "Program.cs (AddScoped)", "Tiêm phụ thuộc thông qua Interface thay vì khởi tạo trực tiếp bằng từ khóa new.", "Giảm sự phụ thuộc chặt (Loose Coupling), dễ dàng Mock khi kiểm thử đơn vị."],
                       ["Layered Modular Architecture", "Core.Database ↔ Services ↔ homestayweb", "Phân tách tầng giao diện, tầng nghiệp vụ và tầng truy cập dữ liệu thành các module rõ ràng.", "Dễ mở rộng thêm Web API cho ứng dụng di động mà vẫn tái sử dụng Core.Database."]
                   ]})

    blocks.append({"type": "h2", "text": "2.5. Công nghệ giao diện người dùng (Frontend) và Thiết kế Responsive"})
    blocks.append({"type": "p", "text": (
        "Đối với một nền tảng đặt phòng nghỉ dưỡng phân khúc trung và cao cấp như LuxStay, ấn tượng thị giác và "
        "sự mượt mà khi thao tác quyết định trực tiếp đến tỷ lệ đặt phòng. Giao diện của hệ thống được xây dựng "
        "trên bộ công nghệ chuẩn web hiện đại, đồng bộ với tệp _Layout.cshtml và Index.cshtml của dự án gốc:"
    )})
    blocks.append({"type": "bullets", "items": [
        "HTML5 ngữ nghĩa (Semantic HTML5): Sử dụng chuẩn cấu trúc <nav>, <main>, <section>, <article>, <footer> giúp tối ưu hóa công cụ tìm kiếm (SEO) và khả năng tiếp cận.",
        "CSS3 & Hệ thống thiết kế Luxury Theme: Sử dụng biến CSS tùy biến, hiệu ứng chuyển cảnh mượt mà (CSS Transitions), bố cục Flexbox/Grid và hệ màu tương phản sang trọng gồm Đen than (#111827), Trắng ngà (#FFFFFF) và Vàng ánh kim (#d4af37).",
        "Bootstrap 5.3.0: Framework CSS đáp ứng (Responsive Mobile-First) với hệ lưới 12 cột (col-md-4 hiển thị 3 cột thẻ homestay trên desktop, tự động co giãn về 2 cột trên máy tính bảng và 1 cột trên điện thoại), tích hợp sẵn Navbar cố định, Carousel đánh giá khách hàng, Modal và Form Validation.",
        "Typography & Iconography: Kết hợp phông chữ có chân cổ điển Playfair Display cho tiêu đề thương hiệu với phông không chân hiện đại Inter cho nội dung đọc (hỗ trợ đầy đủ tiếng Việt) cùng bộ biểu tượng vector Font Awesome 6.",
        "JavaScript ES6 & Unobtrusive Validation: Xử lý trình chiếu ảnh nền Hero Banner tự động chuyển đổi, tính toán tạm tính tiền phòng tức thì khi người dùng thay đổi ngày nhận/trả trên giao diện và kiểm tra hợp lệ biểu mẫu phía trình duyệt trước khi gửi lên máy chủ."
    ]})

    blocks.append({"type": "h2", "text": "2.6. Cơ sở lý thuyết về bảo mật ứng dụng Web"})
    blocks.append({"type": "p", "text": (
        "Hệ thống quản lý khách sạn và homestay lưu trữ nhiều dữ liệu nhạy cảm như thông tin cá nhân khách hàng "
        "(họ tên, email, số điện thoại, số CCCD), lịch sử lưu trú và dữ liệu doanh thu. Do đó, các nguyên tắc bảo "
        "mật theo chuẩn OWASP Top 10 được lồng ghép ngay từ giai đoạn thiết kế:"
    )})
    blocks.append({"type": "bullets", "items": [
        "Xác thực và Phân quyền theo vai trò (Authentication & RBAC): Sử dụng ASP.NET Core Cookie Authentication kết hợp thuộc tính [Authorize(Roles = \"Admin,Staff\")] để bảo vệ nghiêm ngặt các đường dẫn quản trị và thao tác nghiệp vụ nhạy cảm.",
        "Băm mật khẩu một chiều có muối (Salted Password Hashing): Tuyệt đối không lưu mật khẩu dạng văn bản thuần (plaintext); sử dụng thuật toán PBKDF2/HMAC-SHA256 (thông qua PasswordHasher<User> của ASP.NET Core) hoặc BCrypt với salt ngẫu nhiên cho từng tài khoản.",
        "Phòng chống SQL Injection: Toàn bộ truy vấn dữ liệu đi qua EF Core LINQ được tự động tham số hóa (Parameterized Queries), loại bỏ nguy cơ chèn mã SQL độc hại từ ô tìm kiếm hoặc tham số URL.",
        "Phòng chống Cross-Site Scripting (XSS): Razor View Engine tự động mã hóa mọi biểu thức @item.Name, @review.Comment trước khi xuất ra DOM HTML; hạn chế tối đa sử dụng @Html.Raw().",
        "Phòng chống Cross-Site Request Forgery (CSRF): Mọi biểu mẫu gửi dữ liệu (POST/PUT/DELETE) như đặt phòng, hủy phòng, cập nhật giá đều bắt buộc kèm mã Anti-Forgery Token (@Html.AntiForgeryToken() và thuộc tính [ValidateAntiForgeryToken]).",
        "Truyền tải an toàn HTTPS & HSTS: Kích hoạt app.UseHttpsRedirection() và app.UseHsts() trong môi trường vận hành để mã hóa toàn bộ lưu lượng giữa trình duyệt và máy chủ."
    ]})

    blocks.append({"type": "h2", "text": "2.7. Môi trường phát triển và công cụ quản lý mã nguồn"})
    blocks.append({"type": "table", "caption": "Bảng 2.2: Danh mục công cụ và môi trường kỹ thuật sử dụng trong dự án LuxStay",
                   "headers": ["Hạng mục", "Công cụ / Nền tảng", "Phiên bản", "Mục đích sử dụng trong dự án"],
                   "rows": [
                       ["IDE phát triển", "Microsoft Visual Studio / VS Code", "2022 / Latest", "Lập trình C#, Razor View, gỡ lỗi (Debug) và quản lý Solution homestayweb.sln"],
                       ["Nền tảng thực thi", ".NET SDK & ASP.NET Core", "8.0 (LTS)", "Biên dịch và chạy ứng dụng Web MVC và thư viện Core.Database"],
                       ["Thư viện ORM", "Entity Framework Core & Design Tools", "8.0.0", "Ánh xạ thực thể, chạy Migrations và truy vấn LINQ tới SQL Server"],
                       ["Cơ sở dữ liệu", "Microsoft SQL Server / LocalDB", "2019 / 2022", "Lưu trữ cơ sở dữ liệu quan hệ LuxStayDb"],
                       ["Quản trị CSDL", "SQL Server Management Studio (SSMS)", "20.x", "Kiểm tra lược đồ bảng, chỉ mục, viết và tối ưu câu lệnh T-SQL"],
                       ["Quản lý mã nguồn", "Git & GitHub", "Git 2.x", "Lưu trữ phiên bản mã nguồn, phân nhánh phát triển và quản lý tài liệu báo cáo"],
                       ["Thiết kế & Kiểm thử", "UML 2.5, xUnit, Postman / k6", "Mới nhất", "Vẽ sơ đồ phân tích thiết kế, kiểm thử đơn vị và đo tải API"]
                   ]})

    return blocks
