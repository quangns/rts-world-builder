# Quy tắc tạo hình và phân bố

## Màu và tỷ lệ

Giữ nét của bộ mẫu đầu tiên bằng tán xanh ô liu sáng ở ngọn, thân nâu có rễ nổi, quả đỏ thành chùm, vàng ấm trên nền đá nâu tối, granite xám lạnh. Đất lộ dưới mỏ và gốc. Dùng màu, hình khối và chiều cao để phân biệt khi thu nhỏ. Kiểm tra cả ảnh xám. Dành độ tương phản cao nhất cho tài nguyên và đơn vị tương tác.

## Thực vật

- Cây gỗ lớn — chia thân bất đối xứng, cành nhỏ dần, tán thành cụm có khoảng hở. Tạo dáng non, trưởng thành và nghiêng gió. Gắn điểm xoay đổ ở vết chặt, giữ gốc còn lại.
- Tre — tạo bụi có thân già cao ở tâm, măng và thân non ngoài mép. Mỗi thân có đốt, thuôn dần, cong nhẹ về ngọn, cành mảnh mang bó lá nhọn. Thay mật độ thân, độ xòe và chiều cao giữa các bụi. Giữ phần gốc cố định khi có gió. Chặt từng thân hoặc từng bụi tùy luật chơi.
- Dừa — tạo trục thân cong liên tục, sẹo lá quanh thân, tàu lá tỏa xoắn từ ngọn, lá chét rủ hai bên gân. Gắn buồng quả sát dưới tán để có thể hái độc lập. Phân bố trên bờ cát hoặc đất thoát nước, tránh ngập thân.
- Bãi quả — tán thấp đan xen, quả tụ ở mép sáng. Tách chùm để giảm dần khi thu hoạch. Chừa chỗ đứng cho người hái ở rìa bãi.
- Cỏ — trộn mảng màu nền với vài cụm lá cong cao thấp, gốc sẫm, ngọn bạc. Rải theo mảng, thưa ở lối mòn, chân công trình và nền đá. Dùng trọng số gió tăng từ gốc lên ngọn, lệch pha theo tọa độ thế giới. Không đặt collider cho từng bụi cỏ.

## Đá và địa hình

- Mỏ vàng và đá — dựng khối chính, khối phụ và vụn chân mỏ theo cùng hướng nứt. Chỉ phần vàng có tính kim loại. Giữ mạch sáng đọc rõ ở xa. Loại từng khối khi khai thác, tránh để đá trên lơ lửng. Phân biệt đá có thể lấy với đá trang trí bằng hình dáng và phản hồi chọn.
- Núi đá — tạo sống núi, sườn phụ, rãnh thoát nước rồi mới thêm nhiễu nhỏ. Chuyển nền từ cỏ sang đất, đá vụn và đá trần theo độ dốc. Đặt đá vụn ở chân dốc và cây trong túi đất.
- Vách núi — dùng mesh riêng cho mặt đứng và phần nhô. Tạo đoạn thẳng, góc lồi, góc lõm, đầu vách, dốc nối. Khóa vị trí đỉnh biên theo lưới và cao độ chung ở mọi LOD. Dùng vật liệu chiếu ba trục nếu UV bị kéo dãn. Kiểm tra ghép 3×3, xoay góc và soi khe dưới ánh sáng xiên. Chặn đi qua vách, mở đường tại dốc đủ rộng.
- Đường đất — vẽ đường tâm spline, lấy mẫu theo độ cong, chiếu xuống nền và trộn mép bằng mặt nạ khoảng cách. Nén đất ở lối đi, thêm vệt bánh nếu phù hợp, cỏ thưa ở mép. Hợp nhất mặt nạ ở ngã rẽ. Tránh hai mặt trùng nhau. Đo bề rộng thông thủy cả ở cua hẹp.
- Vật liệu — đồng bộ tỷ lệ vân trên các mảnh ghép, thêm biến thiên lớn để giảm lặp. Dùng sRGB cho màu nền, dữ liệu tuyến tính cho roughness, metallic và normal. Tránh vẽ bóng nắng cố định vào màu nền.

## Bố trí thử

Chạy từ thư mục skill bằng Python 3, không cần thư viện ngoài.

    python3 scripts/scatter.py --seed 42 --size 64 --road 4 --group bamboo:18:1.2 --group coconut:9:1.8

Đọc JSON từ stdout. Mỗi nhóm là id, số điểm và bán kính chiếm đất tính bằng mét. Mặt bằng vuông tâm (0,0), trục Y lên, đường thẳng chạy dọc Z qua tâm. Road là toàn bộ chiều rộng hành lang trống. Các điểm khác nhóm cũng tránh nhau. Gán biến thể theo chỉ số từ 0, xoay theo độ. Thêm nhóm vào cuối để giữ vị trí cũ. Với đường cong thay điều kiện khoảng cách bằng khoảng cách nhỏ nhất đến các đoạn của đường tâm. Chiếu lại điểm lên địa hình thật, lọc nước, độ dốc và kiểm tra lối đi. Nếu thiếu chỗ, tăng diện tích hoặc giảm mật độ. Script chỉ tạo tọa độ.
