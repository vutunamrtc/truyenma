---
name: ke-chuyen-ma
description: "Viết và dựng video kể chuyện ma, kinh dị suy luận tiếng Việt kiểu hoạt hình 2D phẳng: kịch bản có luật cấm và ba cú lật, giọng đọc trầm, nền rợn, hiệu ứng, phụ đề, xuất MP4 ngang 1920x1080. Dùng khi người dùng muốn làm chuyện ma, truyện kinh dị, creepypasta, chuyện tâm linh, chuyện đêm khuya, video kiểu Bảy đồng xu, chỉ cần kịch bản ma, hoặc sửa/dựng tiếp một tập đã làm bằng skill này, kể cả khi họ không nhắc tên skill."
---

# Kể chuyện ma

Thứ giữ người xem là **câu đố có luật**, không phải hù dọa: đưa luật, cho nhân vật lách luật, rồi cho thấy vì sao luật tồn tại. Hình đơn giản, giọng tỉnh, nhiều khoảng lặng.

`$S` bên dưới là thư mục `scripts/` của skill này. Dự án đặt ở nơi người dùng chọn, mặc định `VideoKeChuyenMa/<ten-truyen>` nếu thư mục đó có sẵn.

## Đọc gì khi nào

| Việc | Đọc |
|---|---|
| Viết hoặc sửa truyện | `references/kich-ban.md` |
| Ghi hiệu ứng, chọn nền, chỉnh giọng | `references/am-thanh.md` |
| Vẽ cảnh | `references/hinh-anh.md`, rồi xem `assets/khung/scenes.py` |
| Xem một phần mở đầu 60 giây hoàn chỉnh | `examples/bay-dong-xu/` |

## Quy trình

Chỉ cần kịch bản thì dừng sau bước 2. Mặc định dựng **60 giây đầu** cho người dùng duyệt giọng và hình trước khi làm cả tập, vì sửa cả tập tốn hơn nhiều. Họ yêu cầu làm thẳng cả tập thì làm.

1. **Ý tưởng.** Người dùng đã có ý thì dùng. Chưa có thì đưa 3 ý khác nghề, khác cú lật, mỗi ý 2 câu, để họ chọn. Họ bảo tự quyết thì chọn một và làm luôn.
2. **Kịch bản đầy đủ** vào `script/KICH-BAN-DAY-DU.md`, kèm bảng manh mối. Tự soát logic theo danh sách cuối `kich-ban.md` trước khi đi tiếp: lỗ hổng ở con số hay manh mối không cứu được bằng hình.
3. **Tạo dự án:** `python $S/new_project.py <dự án>`. Thay truyện mẫu trong `script/lines.json` bằng câu của mình, mỗi câu một mục.
4. **Giọng:** `python $S/tts.py <dự án>`, rồi `python $S/check_voice.py <dự án>`. Câu bị báo "NGHE LẠI" thường do chữ địa phương hoặc tên riêng: whisper cũng hay nghe nhầm, nên chỉ viết lại qua trường `say` khi lời nghe ra khác hẳn.
5. **Âm thanh:** `python $S/audio.py <dự án>`. Lệnh in mốc từng câu. Khóa phần tiếng xong mới vẽ, vì mọi cảnh bám theo giọng.
6. **Hình:** viết `scenes.py`, chạy `python $S/build.py <dự án>`, rồi `python $S/render.py <dự án> soi` và **mở bảng ảnh ra xem**. Sửa, soi lại những giây cần soi: `soi 7.1,7.3`.
7. **Xuất:** `python $S/render.py <dự án> xuat`. Mất khoảng 1 phút cho mỗi phút phim, nên chạy nền với tập dài. Xem bảng ảnh của bản xuất rồi mới giao.

Đổi lời, giọng hoặc khoảng nghỉ thì chạy lại từ bước 4. `tts.py` chỉ tạo lại câu có thay đổi. Hình tự bám theo mốc mới.

## Soi hình cần thấy gì

- Thẻ chữ và phụ đề không che mặt, không che con số.
- Đồ vật và con số khớp lời kể ở từng mốc: đang nói sáu thì hình có sáu.
- Khung ngay trước và ngay sau mỗi điểm lật.
- Cảnh kế nhau khác cỡ khung hoặc khác bối cảnh.

## Khi giao

Nói rõ âm thanh chỉ được **đo**, chưa ai nghe, và nhờ người dùng nghe thử giọng, hiệu ứng, và nền trên loa điện thoại. Nêu độ dài thật của phần đã dựng và phần chưa dựng.

## Ranh giới

- Cốt truyện, tên kênh, nhân vật phải mới. Các truyện mẫu trong skill chỉ để học cách làm. Người dùng đưa video của kênh khác thì học cấu trúc, không chép lời.
- Không gắn chuyện ma với người thật, vụ án thật hay gia đình có thật.
- Chuyện hư cấu thì không giới thiệu là chuyện có thật.
- Giọng nhân bản chỉ dùng khi đó là giọng của người dùng hoặc họ có quyền dùng.

## Cần có trên máy

Chạy `python $S/doctor.py` ở lần đầu, hoặc khi một lệnh báo thiếu đồ. Nó chỉ ra từng thứ còn thiếu.

- **Máy đã chạy bộ cài cho người mới:** Python riêng nằm ở `~/.ke-chuyen-ma/env`. Các script tự chuyển sang Python đó. Máy không có lệnh `python` thì gọi thẳng `~/.ke-chuyen-ma/env/Scripts/python.exe` (Windows) hoặc `~/.ke-chuyen-ma/env/bin/python` (Mac).
- **Chưa có gì:** thư mục gốc có `CAI-DAT-WINDOWS.bat` hoặc `cai-dat/mac.sh` thì nhờ người dùng chạy file đó rồi mở lại ứng dụng. Không có bộ cài thì cần `ffmpeg`, Node 22 trở lên và các thư viện trong `requirements.txt` của skill này, Python 3.12.
- Thiếu thứ gì phải tải về thì hỏi người dùng trước. Không có VieNeu-TTS vẫn làm được bằng giọng tự thu.

Chữ dùng Segoe UI và Palatino Linotype có sẵn của Windows. Máy không có hai phông đó tự chuyển sang Be Vietnam Pro kèm trong skill, nên chữ có thể rộng hơn: soi lại thẻ chữ và phụ đề.
