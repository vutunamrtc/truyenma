# Giọng, nền và hiệu ứng

Mọi thứ khai trong `script/lines.json`.

## Phần đầu file

| Trường | Ý nghĩa |
|---|---|
| `voice` | Giọng chính. Mặc định `Đức Trí` (nam miền Nam, trầm, đọc truyện). Xem hết: `tts.py <dự án> --voices` |
| `tempo` | Tăng tốc đọc, giữ cao độ. Mặc định 1.08 |
| `duration` | Số giây cần vừa khít, script co giãn khoảng nghỉ. `null`: để tự nhiên. Khoảng nghỉ bị nhân dưới 0,7 thì nên bớt câu |
| `tail` | Giây hình còn lại sau câu cuối |
| `ambience` | Danh sách `{type, from, to, gain}`. Bỏ `from`/`to` là cả bài |
| `quiet` | Danh sách `{from, to}`: đoạn hạ nền, dùng cho tựa và kêu gọi |
| `bed_gain` | Nhân độ lớn nền, mặc định 1 |

Nền có sẵn: `night` (dế), `day` (côn trùng ngày), `water`, `rain`, `wind`. Tiếng ù trầm và tiếng rít xa luôn có. Không dùng nhạc có giai điệu vì nó báo trước cảm xúc cho người xem.

## Từng câu

```json
{"id":"L03","text":"Trong lon có bảy đồng xu.","pause":1.3,
 "sfx":[{"type":"coin","at":0.62,"name":"seventh"},{"type":"boom","at":0.65}]}
```

- `pause`: nghỉ sau câu. Thường 0,5–0,7. Trước hoặc sau điểm lật 1,2–2,2. Khoảng nghỉ tạo không khí nhiều hơn hiệu ứng.
- `caption`: chữ phụ đề nếu khác lời đọc, ví dụ thêm ngoặc kép cho lời thoại.
- `say`: chữ đưa cho máy đọc nếu cần viết lại để đọc đúng.
- `voice`: đổi giọng riêng câu này. Hợp cho tiếng nói của hồn ma, tách thành câu riêng: *Thục Đoan*, *Mỹ Duyên* (nữ miền Nam).
- `temp`: 0,8 là đều, tăng lên thì biểu cảm hơn và dễ sai hơn. `gain`: độ lớn câu.

**Mốc `at`:** số từ 0 tới 1 là vị trí trong câu. Chuỗi `"+0.4"` là 0,4s sau khi câu dứt. `"-0.3"` là 0,3s trước khi câu bắt đầu. Danh sách là nhiều mốc.
**Lặp:** `"repeat":6,"every":0.3`, hoặc `"until":["L17","+0.2"]` với `every` (nhịp tim mặc định 1,04s).
**`name`:** đặt tên để hình bắt đúng mốc bằng `c.ev('seventh')`. Loại `mark` là mốc không tiếng.

## Hiệu ứng có sẵn

| Loại | Dùng khi |
|---|---|
| `boom` | Điểm lật. Tối đa khoảng một lần mỗi 60–90 giây, dùng nhiều là hết sợ |
| `heartbeat` | Có thứ vô hình. Kéo dài một đoạn, rồi tắt hẳn khi hết nguy |
| `knock` `coin` `thump` `splash` `drip` `creak` `scrape` | Tiếng của vật trên hình, khớp đúng khung nó xảy ra |
| `breath` | Một, hai lần cả tập |
| `wind` | Một luồng gió đi ngang |

Mỗi hiệu ứng phải có nguyên nhân trên hình hoặc trong lời. Cần tiếng mới thì viết thêm một hàm vào `FX` trong `scripts/audio.py`.

## Mức chuẩn

Giọng khoảng -13 dB, nền thấp hơn giọng 22–27 dB, tổng -14 LUFS (`render.py xuat` tự chỉnh), đỉnh dưới -1 dBFS. Loa điện thoại gần như không phát được dưới 150 Hz, nên đừng để điểm lật chỉ dựa vào `boom`: luôn có thêm hình hoặc một tiếng cao như `coin`, `knock`.

## Tự thu giọng

Đặt file vào `assets/voice/thu/<id>.wav`. Câu đó bỏ qua máy đọc, bỏ qua `tempo`, vẫn được cân độ lớn và khớp hình.
