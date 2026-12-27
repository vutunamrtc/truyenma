# Viết kịch bản

Mục lục: Xương sống · Khung thời gian · Cách viết câu · Mẫu trống · Đừng lặp · Tự soát

## Xương sống

1. **Một thứ đếm được hoặc kiểm được** làm trục: đồng xu, tiếng gõ cửa, bậc thang, cây nhang, cái chén. Người xem tự kiểm được thì họ tham gia vào truyện.
2. **Nghề hoặc tục lệ có thật** và một người thầy dặn 3–4 điều. Luật nghe như kinh nghiệm nghề, không như bùa chú.
3. **Lý lẽ sai nghe rất đúng.** "Luật cấm A, cấm B, đâu có cấm C." Người xem gật đầu theo, nên khi vỡ ra họ cũng thấy có lỗi.
4. **Leo thang ba lần:** lần một còn giải thích được, lần hai tận mắt thấy, lần ba nó lên tiếng.
5. **Ba cú lật:**
   - Lật 1: cái sai không nằm ở chỗ mình tưởng.
   - Lật 2: chuyện này dính tới người thầy, giải luôn cái tật lạ của ông.
   - Lật 3: chính người kể cũng có phần, và người xem đã thấy manh mối từ đầu.
6. **Lõi là tình người.** Hồn ma muốn một điều rất nhỏ: được gọi tên, được đợi, được một lời xin lỗi.
7. **Câu hỏi bỏ ngỏ** có hai cách trả lời đều hợp lý. Đó là thứ kéo bình luận.

## Khung thời gian

Tính theo phần trăm vì tập có thể dài 5 hay 13 phút. Nhịp đọc khoảng 150–165 tiếng mỗi phút, đã tính nghỉ.

| Phần | % | Việc |
|---|---|---|
| Móc câu | 0–4 | Luật → số sai → lời dặn → "Tôi không nghe" → hậu quả |
| Tựa | 4–5 | Tên chuyện, giao việc: "nghe cho kỹ điều thứ ..." |
| Bối cảnh | 5–9 | Tôi là ai, nghề gì, thầy là ai, một cái tật lạ |
| Điều dặn | 9–17 | Mỗi điều 1–3 câu |
| Vào việc | 17–22 | Còn lại một mình |
| Sự cố và lý lẽ sai | 22–33 | Đếm ra số sai, tự thuyết phục mình |
| Leo thang | 33–45 | Ba lần |
| Lật 1, chứng cứ | 45–62 | Thầy hỏi một câu làm đứng hình |
| Lật 2 | 62–70 | Chuyện ngày xưa của thầy |
| Hiểu luật, đóng việc | 70–80 | Từng điều dặn có nghĩa mới |
| Lật 3, dư âm | 80–97 | Câu hỏi chưa dám hỏi |
| Kêu gọi | 97–100 | Hai câu hỏi, hẹn đêm mai |

60 giây đầu gồm móc câu, tựa và bối cảnh, khoảng 150–165 tiếng, 15–18 câu. Kết đoạn bằng một hình lạ không lời.

## Cách viết câu

- Ngôi thứ nhất. Chọn một vùng miền rồi giữ nguyên: miền Tây thì *vô, liệng, biểu, nhứt, tía*. Chọn giọng đọc đúng vùng.
- Mỗi mục trong `lines.json` là một câu đọc một hơi, dưới 80 ký tự.
- Điểm lật là câu rất ngắn, đứng một mình: "Bảy." / "Tôi lỡ mở rồi."
- Tả ma bằng việc nó làm và dấu nó để lại: cái khăn lõm xuống, vệt bùn trước cửa. Không tả mặt.
- Giải thích đời thường trước, bác bỏ sau.
- Viết số bằng chữ. Máy đọc sẽ đọc đúng và phụ đề khớp tiếng.
- Bỏ câu bình luận cảm xúc kiểu "tôi vô cùng sợ hãi". Kể việc tay chân làm gì.

## Mẫu trống

```
Nghề / tục lệ:      ___            Vùng miền: ___
Thứ đếm được:       ___            Số đúng: ___   Số sai: ___
Điều dặn 1:         ___            nghĩa thật (lộ ở phần hiểu luật): ___
Điều dặn 2:         ___            nghĩa thật: ___
Điều dặn 3:         ___            nghĩa thật: ___
Điều dặn 4:         nghe/thấy ___ thì đừng ___
Tật lạ của thầy:    ___            vì ___
Câu nói vu vơ:      ___            hóa ra ___
Lý lẽ sai:          cấm ___, cấm ___, đâu có cấm ___
Leo thang:          1 tưởng ___ / 2 thấy ___ / 3 nghe ___
Lật 1 / 2 / 3:      ___ / ___ / ___
Hồn ma chỉ muốn:    ___
Câu hỏi bỏ ngỏ:     ___ hay ___?
```

## Đừng lặp

Khung này dễ sinh ra những tập giống nhau. Trước khi viết, xem các tập đã có trong thư mục dự án và đổi **ít nhất ba** thứ: nghề, thứ đếm được, hướng sai (dư, thiếu, sai thứ tự, sai giờ, sai chỗ), quan hệ thầy trò (cha con, chị em, hai người lạ), hồn ma muốn gì, dạng câu hỏi cuối. Cũng không nhất thiết phải bốn điều dặn hay "số lớn hơn một".

Hướng gợi ý: canh đèn hải đăng, gác chắn tàu, thợ may áo cưới, người giữ nhà trọ, trực tổng đài đêm, người chép gia phả, đưa đám, coi đập nước, thợ chụp ảnh thờ, xe ôm cuối bến.

## Tự soát

- Liệt kê từng con số và cộng lại ở từng thời điểm. Có khớp không?
- Mỗi cú lật có ít nhất hai manh mối nằm trước đó không? Ghi thành bảng *Gài → Giải*.
- Vì sao thầy không nói thẳng lý do ngay từ đầu? Phải có câu trả lời hợp tình.
- Nếu hồn ma làm chuyện này lâu rồi, sao tới giờ mới giải được?
- Bỏ câu hỏi cuối đi, truyện còn trọn không? Phải còn.
- Đọc móc câu một mình: có con số, có điều cấm, có hậu quả chưa?
