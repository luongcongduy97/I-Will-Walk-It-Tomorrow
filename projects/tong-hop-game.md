# Tổng hợp game

## I'll Walk It Tomorrow

Cập nhật: 28/12/2026

- **Repo:** https://github.com/luongcongduy97/I-Will-Walk-It-Tomorrow (nhánh `main`, commit `e3d4172`)
- **Nộp cho:** Borrowed Tomorrow và AI Agent Battle #1: Christmas Jam (chủ đề SNOWBALL). Hạn chung 20:00 ngày 29/12/2026, giờ Việt Nam.
- **Dạng:** game trình duyệt, một file `index.html`, kèm tài liệu thiết kế `design.md`. Một ván khoảng 5 đến 7 phút.

### Ý tưởng chính

- Ba đêm trước Giáng sinh, người chơi thắp đèn cho 16 nhà trước nửa đêm.
- Nhà nào xa quá thì vay bước chân của ngày mai: đèn sáng ngay, đêm sau phải tự đi lại đúng đường đó.
- Nợ là quả cầu tuyết lăn theo sau. Vay càng dài thì cầu càng to, trả không kịp thì đèn tắt và nợ dồn sang đêm sau.
- Không có game over. Cú lật cuối: người cuối cùng chưa về nhà chính là người thắp đèn.

### Kỹ thuật

- three.js r188, chạy WebGPU và tự chuyển sang WebGL 2 khi cần.
- Hình, nhạc và tiếng động đều sinh bằng code, không có file ảnh hay file âm thanh.
- Chơi được bằng chuột, bàn phím và cảm ứng. Có tắt tiếng, chỉnh âm lượng và giảm chuyển động.

### Đợt nâng cấp âm thanh, 28/12/2026

- **Nhạc:** giữ giai điệu cũ, dài gấp ba (khoảng 40 giây mới lặp), dàn nhạc dày dần theo từng đêm và theo số nhà đã sáng.
- **Kể chuyện bằng tiếng:** nhà mình luôn thiếu nốt mở đầu bài hát, không có tiếng cửa và bếp lửa cho tới cuối game. Chín bước cuối, tiếng hộp nhạc chuyển dần thành tiếng của bóng mờ.
- **Tiếng động:** làm lại bước chân, cầu tuyết, thắp đèn, chuông nhà thờ, gió. Thêm suối, cú, chim, xe tuần lộc, nút bấm.
- **Dễ nghe:** âm lượng đều hơn giữa các cảnh, phần âm chói trong nhạc đêm Giáng sinh giảm khoảng 6 dB.

### Trạng thái

- Đã xong: bot chơi trọn game trong Chromium, từ màn mở tới đoạn kết, không lỗi.
- Chưa làm: nghe thử bằng tai; thử trên Safari, Firefox và điện thoại thật.
