---
name: rts-world-builder
description: Thiết kế, dựng và kiểm tra tài nguyên, thảm thực vật, địa hình 3D cho game chiến thuật RTS và bản đồ tự nhiên. Dùng khi làm concept, mesh GLB, biến thể cây tre, dừa, bãi quả, mỏ vàng, đá, núi, vách, đường đất, cỏ, phân bố theo hệ sinh thái, trạng thái khai thác hoặc tối ưu cảnh cho game.
---

# Dựng thế giới RTS

Trả lời theo ngôn ngữ người dùng. Đọc [quy tắc tạo hình](references/world.md) cho nhóm cần dựng. Giữ thống nhất giữa các lần mở rộng bằng thông số dự án và mẫu đã duyệt.

## Chọn đầu ra

- Xem thử kiểu dáng hoặc ảnh concept → dùng công cụ tạo ảnh, ghi rõ concept. Với nhiều mẫu, dùng cùng góc máy và ánh sáng, có khoảng trống giữa các mẫu. Đối với bản đồ, trình bày một cảnh liên tục ở tầm chơi.
- Dựng 3D, xuất asset hoặc tích hợp game → tạo hình học thật bằng công cụ khả dụng, xuất đúng định dạng yêu cầu, mặc định GLB. Khi có dự án, đọc quy ước thư mục, tỷ lệ, engine, camera, va chạm và vật liệu trước khi sửa. Giữ nguyên tài sản khác. Nếu thiếu công cụ xuất, cung cấp mã dựng chạy được và nêu phần chưa kiểm chứng.
- Video xoay, demo tương tác, ảnh đối chiếu mô hình → dùng chính mesh đã xuất cho mọi góc. Không lấy ảnh concept làm bằng chứng kiểm thử mesh. Với ảnh một góc, chỉ rõ phần khuất suy dựng. Tạo thiết kế riêng khi người dùng chỉ nêu tên game tham khảo.
- Với yêu cầu mở, mặc định phong cách bán hiện thực, vật liệu tự nhiên, bóng mềm, camera trực giao nghiêng xuống 38° so với phương ngang, phương vị 45°, 1 đơn vị = 1 m. Giữ màu gốc dưới ánh sáng trung tính trước khi thêm nắng ấm. Dùng người cao 1,7 m làm mốc nội bộ.

## Dựng và mở rộng

1. Chốt công dụng, vùng sinh thái, kích thước và đường bao ở tầm chơi. Ghép thử một mẫu với tài nguyên đã có. Khi làm bộ, tạo ít nhất ba dáng khác nhau nếu người dùng chưa quy định số lượng.
2. Tách gốc, thân, tán, vật phẩm thu hoạch hoặc từng khối quặng theo cách game thay đổi trạng thái. Giữ pivot ở chân và cùng hệ tọa độ khi đổi trạng thái. Đặt vùng chọn, điểm tiếp cận và collider riêng. Cập nhật vùng đi lại khi mất vật cản.
3. Dựng khối lớn trước, sau đó chi tiết vừa và vật liệu bề mặt. Dùng mặt nạ độ dốc, độ ẩm, độ cao và khoảng cách đến đường khi đặt cảnh. Dùng scripts/scatter.py nếu cần tạo tọa độ theo cụm trên mặt phẳng. Xem cách dùng ở cuối tài liệu tham chiếu.
4. Tối ưu theo thiết bị. Dùng instance cho mẫu lặp, chia theo vùng để loại vật ngoài khung hình, giảm lớp lá chồng nhau. Giảm chi tiết ở xa theo kích thước trên màn hình, giữ dáng và dấu hiệu nhận loại. Không gán sẵn lợi ích hiệu năng khi chưa đo.
5. Với bộ asset, lưu thông số tái tạo trong manifest đi kèm dự án. Ghi id ổn định, phiên bản, nguồn, biome, kích thước mét, trục, pivot, biến thể, seed, vật liệu dùng chung, đường dẫn mesh từng LOD và trạng thái, collider, tính đi qua được, góc máy. Khi thêm loài mới, kế thừa quy ước cũ và thêm id mới. Giữ nguyên seed và id của loài cũ.

## Kiểm tra trước khi giao

Mở lại file xuất, kiểm tra kích thước, vật liệu và texture, normals, số tam giác, điểm neo, đường bao từ trên và ngang. So sánh góc chơi với cận cảnh. Ghép thử các biên, rà vật lơ lửng hoặc xuyên đường. Với cảnh chơi, thử đường đi giữa hai đầu đường và từ đường đến từng bãi khai thác bằng bán kính đơn vị thật. Kiểm tra khi đổi trạng thái, LOD và khi xoay camera. Báo rõ phép thử đã chạy, thiếu sót và giả định. Chỉ xác nhận tương thích engine sau khi thử trong engine đó.
