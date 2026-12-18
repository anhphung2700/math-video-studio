---
name: video-giai-toan
description: Làm video giải toán dọc 9:16 bằng studio_core (lessons/<ten_bai>.py -> build.py --qa -> --final -> push). Dùng khi người dùng gửi đề toán và muốn ra video.
---

Luôn theo CLAUDE.md của repo (6 hồi, phong cách sách in, chuẩn 3D, luật push + link). Tóm tắt các điểm hay sai:

## 1. Giải đề trước khi viết lesson
- Đọc kỹ từng chữ, số, dấu, đơn vị của đề; tự giải và kiểm lại 2–3 lượt độc lập trước khi viết lời thoại.

## 2. Hồi 1: đọc TRỌN VẸN đề rồi mới tóm tắt
- `s1_0` = 1 câu Hook 10–16 chữ nói như người thật: thách đoán / chỉ bẫy / lật ngược, cụ thể vào đối tượng của bài.
  Không chào hỏi, không khen bài ("rất thú vị", "rất hay", "hôm nay", "cùng nhau"... `build.py` chặn).
- Khuyến khích (không bắt buộc) cảnh mở đầu bằng hình khi bài có hình đẹp: hình chuyển động -> dừng ở đại lượng
  cần tìm có dấu "?" -> câu hỏi chữ to ở Vùng 3, rồi thu hình nhỏ lên header suốt lúc đọc đề. Hình phải đúng với đề
  (có `assert`). Mẫu: `cold_open()` trong `lessons/led_5x5_chuyen_mau.py`; chi tiết ở CLAUDE.md mục Hồi 1.
- `s1_1 ... s1_n` đọc NGUYÊN VĂN toàn bộ đề, đúng chữ trên màn hình, đến hết câu hỏi cuối.
  Chỉ đổi ký hiệu sang lời đọc (`5 \times 5` -> "năm nhân năm"). Không lược, không gộp ý, không "tóm tắt/tóm lại/tức là".
- Đoạn đang đọc sáng, các đoạn khác mờ 0.28; đề dài chia 1–2 trang `vung2_3`.
- BẮT BUỘC khai báo `DE_BAI = "..."` (toàn văn đề dạng lời đọc; thiếu là `build.py` dừng). `build.py` kiểm từng câu có mặt nguyên văn, đúng thứ tự
  trong thoại `s1_*`; sai là dừng build.
- `build.py` KHÔNG so được chữ trên màn hình với lời đọc: tự đối chiếu từng đoạn `make_paragraph` với đoạn thoại.
  Lỗi hay gặp: màn hình ghi nguyên văn nhưng thoại lại kể lại theo ý ("Bảng năm nhân năm, 25 ô..."). Sai.
- Sau QA, trích vài khung hình trong lúc đọc đề (ffmpeg -ss) để chắc đoạn đang sáng khớp với đoạn đang đọc.
- Chỉ sau khi đọc xong mới sang Hồi 2: `FadeOut` đề, nhãn "Tóm tắt đề", `s2_1` mở bằng "Tóm tắt lại, ...".

Khung mẫu:
```python
DE_BAI = ("Cho hình chóp S.ABCD có đáy là hình vuông cạnh a. ... "
          "Tính khoảng cách từ A đến mặt phẳng SBC.")
SEGMENTS = [
    ("s1_0", "<Hook 10-16 chữ>"),
    ("s1_1", "Cho hình chóp S.ABCD có đáy là hình vuông cạnh a. ..."),   # đọc nguyên văn đoạn 1
    ("s1_2", "Tính khoảng cách từ A đến mặt phẳng SBC."),                  # câu hỏi cuối, nguyên văn
    ("s2_1", "Tóm tắt lại, ..."),                                          # Hồi 2 mới tóm tắt
    ...
]
```

## 3. Build và QA
1. `python build.py lessons/<ten_bai>.py --qa`, mở xem MỌI ảnh `assets/<ten_bai>/qa_*.png`, kiểm 7 tiêu chí (a)–(g).
2. Sạch 100% -> `python build.py lessons/<ten_bai>.py --final`.
3. `git add -f output/<ten_bai>_final.mp4`, kiểm `git ls-files`, commit, push.
4. Báo cáo thông số; 2 dòng cuối là link tải 1 chạm và link thư mục output.
