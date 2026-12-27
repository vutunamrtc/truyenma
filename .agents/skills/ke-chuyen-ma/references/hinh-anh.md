# Vẽ cảnh

Mục lục: Khung một cảnh · Mốc thời gian · Kho hình · Nhân vật · Chữ · Diễn hoạt · Phong cách · Lỗi hay gặp

## Khung một cảnh

`scenes.py` khai cảnh theo thứ tự. Cảnh tự kéo dài tới cảnh sau, nên không phải tính độ dài.

```python
from kit import *
phim=Phim(__file__.replace('\\','/').rsplit('/',1)[0],'Tên truyện')

@phim.canh('dan',tu='L04')            # bắt đầu 0,12s trước câu L04
def dan(c):
    s=c.id                             # tiền tố cho mọi id trong cảnh
    svg=defs(s)+bg(s)+glow(s,1500,220,760)+bust(s+'p','sau',620,480,3,s)+vg(s)
    js=f'''const k={c.talk('L04')};R.scene("{s}",D,t=>{{R.face("{s}p",t,{{talk:k}});R.card("{s}-1",t,{c.f('L04',.6)})}});'''
    return svg,the(f'{s}-1',1060,400,'Đừng mở','do'),js

phim.xuat()                            # luôn ở cuối
```

Hàm trả về ba thứ: SVG (khung 1920×1080), HTML chữ nổi, JS. Trong JS, `D` là độ dài cảnh, `t` là giây tính từ đầu cảnh. Vì nằm trong f-string nên ngoặc nhọn của JS viết đôi `{{ }}`.

`@phim.canh('x',tu='L17',sau=.12)` bắt đầu cảnh sau khi câu L17 đọc xong, dùng cho hình không lời.

## Mốc thời gian

| Gọi | Trả về (giây, tính từ đầu cảnh) |
|---|---|
| `c.f('L05',.5)` | Giữa câu L05. Bỏ số thứ hai là đầu câu |
| `c.ev('ten')` | Mốc hiệu ứng đã đặt `name`. Nhiều mốc thì là danh sách |
| `c.talk('L05')` | Dữ liệu mấp máy miệng, đưa vào `R.face(...,{talk})` |

## Kho hình (kit.py)

| Hàm | Là gì |
|---|---|
| `defs(s)` | Bắt buộc đầu mỗi cảnh: màu, quầng sáng, khăn rằn |
| `vg(s)` | Tối bốn góc, đặt cuối SVG |
| `glow(s,x,y,r)` | Quầng đèn, id `{s}-g`, chỉ một cái mỗi cảnh |
| `river(s,dusk,hor)` | Sông và trời. Cần gọi `R.waves` để có sóng |
| `ground(s,mode,hor)` | Đồng đất, gò mả. `dem` `chieu` `sang` |
| `room(s)` | Trong nhà gỗ, sàn từ y=820 |
| `planks(s)` | Mặt ván nhìn từ trên, để đếm vật |
| `bg(s)` | Nền nâu tối cho cận mặt |
| `house` `grave` `altar` `door(id,…)` `lantern` `boat(s)` `tin(s,…)` `coin(id,…)` `hand(id,màu áo,màu da)` | Đạo cụ |
| `fogs(s)` | Sương, đi cùng `R.fog` |

`tin()` trả về hai lớp (sau, trước) để vật rơi lọt vào giữa. Truyện cần đạo cụ mới thì vẽ ngay trong `scenes.py` bằng hình cơ bản với nét `{ST}`. Vẽ đúng vật trong truyện, đừng thay bằng vật gần giống có sẵn.

## Nhân vật

`person(p,tên,x,y,cỡ)` toàn thân, (x,y) là chân. `bust(p,tên,x,y,cỡ,s)` cận mặt, cỡ khoảng 3. Tên có sẵn: `sau tin che vo chong linh thay co`. Người mới: `nhan_vat('bay','thay','#4B5A52')`. Kiểu `sau` có khăn rằn nên `person` phải truyền `sid=s`.

`R.face(p,t,{talk,look,seed,brow})`: `look` từ -1 tới 1; `brow` âm là lo, dương là nghiêm; `seed` khác nhau cho từng người để không chớp mắt cùng lúc. Chỉ người đang nói mới có `talk`. Mắt nhìn về thứ người xem cần nhìn.

## Chữ

`the(id,x,y,chữ,màu,cỡ)`: `''` kem = thông tin, `do` = nguy hiểm, `vang` = mấu chốt, `xanh` = đúng, đủ. Giữ đúng nghĩa màu suốt tập.
`so(id,x,y,chữ,cỡ,do=False)`: số lớn. Vàng khi đúng, đỏ khi sai.

Thẻ rút gọn ý, không chép lại phụ đề. Giữ trên hình ít nhất 0,5s cộng 0,3s mỗi chữ. Vùng y trên 880 dành cho phụ đề.

## Diễn hoạt (rig.js)

| Hàm | Việc |
|---|---|
| `R.e(t,a,d)` | 0→1 mượt, bắt đầu ở giây a, dài d |
| `R.cam(id,k,ox,oy,dx,dy)` | Máy: phóng k quanh điểm (ox,oy), xê dịch dx,dy |
| `R.card(id,t,a,b)` | Thẻ hiện ở a, ẩn ở b |
| `R.pop(id,t,a,b)` | Số bật ra ở a |
| `R.set(id,{…})` | Đặt thuộc tính SVG |
| `R.waves` `R.fog` `R.flick(t)` | Sóng, sương, đèn chập chờn |

Mọi thứ phải là hàm của `t`. Không dùng `Math.random`, `Date`, `setTimeout`, vì phim được chụp từng khung theo thứ tự bất kỳ.

## Phong cách

- Hình phẳng, viền đậm `{ST}`, một nguồn sáng vàng, góc tối. Đêm xanh lam, trong nhà nâu, chiều cam.
- **Cắt thẳng** giữa các cảnh. Không hòa tan, không trượt.
- Máy mặc định đứng yên hoặc đẩy vào chậm `1+.012*t`. Đẩy nhanh, rung nhẹ, nền ngả đỏ chỉ dành cho điểm lật.
- Cảnh dài 3–8 giây ở đoạn mở đầu, 10–25 giây ở thân truyện nếu trong cảnh có vật thay đổi.
- Chọn 5–6 bối cảnh cho cả tập và quay lại chúng. Bối cảnh lặp mà có một thứ khác đi chính là chỗ gây sợ.
- Không vẽ mặt ma, máu, xác. Cho thấy dấu vết.

## Lỗi hay gặp

- Quên tiền tố `{s}` ở id: cảnh này điều khiển nhầm cảnh kia.
- Vật xuất hiện trước lời hoặc trước tiếng: dùng `c.ev`, đừng gõ số giây.
- Nhân vật tóc đen trên nền đen: chuyển quầng sáng ra sau lưng họ.
- Tay áo, tóc, đạo cụ bị cắt ở mép khi máy đẩy vào: soi khung cuối cảnh.
