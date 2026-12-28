# 🟠 I'LL WALK IT TOMORROW

Tài liệu thiết kế. Một game trình duyệt nộp hai jam, hạn chung 20:00 ngày 29/12/2026 giờ Việt Nam:

1. **Borrowed Tomorrow**: được lợi bây giờ, phải trả sau.
2. **AI Agent Battle #1: Christmas Jam**: chủ đề SNOWBALL, chấm Fun, Looks & Sound, Christmas Spirit.

Repo có đúng 2 file: `design.md` (tài liệu này) và `index.html` (toàn bộ game). Toàn bộ mã, hình, âm thanh, nhạc và chữ trong game do Claude Code làm. Hình và âm thanh tạo bằng code. Phần ngoài duy nhất là thư viện three.js và phông chữ, đều lấy từ CDN.

---

## 1. Story

Ba đêm cuối trước Giáng sinh ở một làng phủ tuyết. Đường vào làng bị tuyết lấp, và mỗi gia đình chỉ tìm được nhà nếu ngọn đèn trước cửa đang sáng. Người chơi là người thắp đèn. Mọi đèn phải sáng trước khi chuông nhà thờ điểm nửa đêm.

Làng rộng, đêm ngắn. Nhà nào không kịp tới thì nhờ "bạn của ngày mai" đi giúp. Bóng ấy đi ngay đêm nay và đèn sáng ngay. Đêm sau, người chơi phải tự đi đúng con đường đó, và lần này có một quả cầu tuyết lăn theo sau lưng.

| Đoạn | Chuyện gì xảy ra | Người chơi hiểu gì |
|---|---|---|
| Mở đầu | Một bóng mờ đi 9 bước, thắp chiếc đèn trước cửa nhà người chơi | Có ai đó đã đi trước mình |
| 22/12 | Nhà cuối ở bên kia con suối chưa đóng băng. Chuông chờ | Ngày mai băng sẽ cứng, nên "bạn của ngày mai" qua được |
| 23/12 | Dấu chân đánh số nằm sẵn trên tuyết, quả cầu đứng ở đầu đường | Ngày mai đã tới, và người phải đi là mình |
| Đêm Giáng sinh | Gấp nhất. Nợ đêm này hẹn rạng sáng | Càng vay, sáng ra càng nhiều cầu lăn |
| Rạng sáng | Trả nợ lần cuối | Không còn đêm nào để lùi |
| Kết | Còn một đoạn 9 bước. Người chơi đi và mờ dần, trong khi một người đứng ở cửa nhìn theo | Bóng mờ lúc mở đầu chính là mình |

Không ai gặp nguy hiểm. Nhà không có đèn thì gia đình ngủ lại quán trọ đầu làng, cửa sổ tối.

Bản đào sâu của cốt truyện này, theo từng cảnh, nằm ở mục 8, và đã có đủ trong game.

## 2. Gameplay

### 2.1 Vòng chơi

1. Đi trên tuyết, tới nhà nào thì đèn nhà đó sáng.
2. Không kịp thì vay: kéo một đường từ nhân vật tới nhà. Đèn sáng ngay.
3. Đêm sau, đường đó thành dấu chân đánh số, và một quả cầu tuyết đứng ở đầu đường vài giây rồi lăn theo.
4. Đi đủ các dấu chân theo thứ tự, trước quả cầu: cầu vỡ thành tia sáng, nhà giữ được đèn.
5. Dấu nào cầu lăn qua trước thì dính vào cầu. Cầu tới cuối đường mà còn dấu chưa trả thì đâm vào nhà, đèn tắt, số bước còn lại sang đêm sau thành quả cầu to hơn.

**Một quyết định, hai mặt.** Khi đang kéo, một quả cầu trong mờ lớn dần ngay dưới chân nhân vật, và nhãn cạnh con trỏ ghi ba dòng: `Fish house: lit right now`, `You owe 29 steps tomorrow`, `big snowball`.

### 2.2 Làng

- Bãi tuyết rộng 34 đơn vị, sâu 18 đơn vị. 1 đơn vị là 1 bước, 1 dấu chân.
- 15 ngôi nhà cần thắp đèn, chia 4, 5, 6 nhà cho ba đêm, cộng nhà của người chơi. Tháp chuông và cây thông lớn ở phía trên.
- Nhà là vật cản: người, đường vẽ và cầu đều phải đi vòng.
- Một con suối cắt góc dưới bên trái. Đêm đầu nước còn chảy, từ đêm hai thành băng đi được.

### 2.3 Vay

- Chuột hoặc chạm: nhấn vào nhân vật rồi kéo tới nhà. Thả ở nhà là vay, thả chỗ khác là huỷ.
- Bàn phím: `Space` để bắt đầu vẽ, phím đi để kéo đường, tới nhà thì `Space` để chốt, `Esc` để huỷ.
- Không cần kéo: bấm nút `Borrow`, chọn một nhà, đọc giá, bấm chốt.
- Đang vẽ thì thời gian chạy còn 12%.
- Kéo lùi theo đường cũ thì đường ngắn lại. Tối đa 80 bước.

### 2.4 Quả cầu tuyết

- **Cỡ theo nợ:** bán kính tăng theo số bước. Nhãn cỡ bằng chữ: small, medium, big, huge.
- **Đứng chờ:** có số đếm trên đầu. Quả đầu tiên chờ 5 giây cộng thời gian để người chơi đi tới nơi, mỗi quả sau chờ thêm tối đa 8 giây (rạng sáng là 9 giây). Người chơi bước lên dấu số 1 thì cầu lăn ngay sau 0,6 giây.
- **Lăn:** luôn chậm hơn người chơi (68% đến 84% tốc độ, cầu to thì nhanh hơn). Càng lăn càng to, để lại rãnh trên tuyết, cuốn theo quà, người tuyết, xe trượt, khúc gỗ trên đường.
- **Tông người chơi:** ngã 2,2 giây rồi đứng dậy, sau đó được miễn va chạm một lúc. Không game over.
- **Đâm nhà:** đèn tắt, tuyết lấp cửa. Đêm sau: số bước bị cầu cuốn cộng 4 bước lãi, cầu to hơn. Trả được thì nhà sáng lại.

Đây là chỗ hai chủ đề gặp nhau: nợ là quả cầu tuyết, để lâu thì to thêm.

### 2.5 Chiều sâu

- Nhà của đêm mai hiện lấp ló: có vòng chấm trước cửa và một ngọn nến trong cửa sổ. Vẽ đường nợ đi ngang đó thì đêm mai vừa trả vừa thắp được. Khi đường đi qua, nhãn ghi thêm `Passes 1 of tomorrow's houses`.
- Hai đường nợ trùng nhau thì đi một lần trả được cả hai.
- Đứng gần nhà rồi mới vay thì nợ ít hơn, nhưng đi lại gần thì tốn giờ.
- **Gia đình về muộn:** mỗi đêm có một đến ba gia đình chỉ lên đường giữa chừng, và luôn là nhà xa người chơi nhất. Nhà cuối cùng xuất hiện khi chỉ còn khoảng 12 đến 15 giây, nên lời mời "vay ngay đi" xuất hiện đúng lúc căng nhất.

### 2.6 Nhịp từng đêm

| Đoạn | Nhà mới | Thời gian | Ghi chú |
|---|---|---|---|
| Mở đầu | nhà mình, do bóng mờ thắp | khoảng 13 giây | người chơi chưa điều khiển |
| 22/12 | 4 | đồng hồ chạy tới 11:58 rồi chờ | nhà thứ 4 ở bên kia suối |
| 23/12 | 5 (2 nhà về muộn) | 80 giây | cầu đầu tiên |
| Đêm Giáng sinh | 6 (3 nhà về muộn) | 76 giây, gấp nhất | nợ đêm này hẹn rạng sáng |
| Rạng sáng | 0 | tới khi mọi cầu lăn xong | không nợ thì bỏ qua |
| Chín bước | nhà mình | không giới hạn | 9 bước của mở đầu, cùng nhịp 1,2 bước mỗi giây |
| Về nhà | 0 | không giới hạn | đi đâu cũng được, bước vào cửa nhà mình thì hết |

Khi không còn việc gì để làm, kim đồng hồ quay nhanh gấp 4 tới lúc gia đình tiếp theo lên đường.

### 2.7 Không bao giờ kẹt

- Đêm đầu chỉ kết thúc khi đã vay, và vay luôn làm được từ mọi chỗ, bằng mọi thiết bị.
- Các đêm sau có đồng hồ. Cầu nào cũng lăn tới cuối đường, nên đêm nào cũng kết thúc.
- Chín bước cuối không giới hạn thời gian, quả cầu ở đó không bao giờ đuổi kịp.
- Đoạn về nhà cũng vậy. Đứng yên 40 giây thì nhân vật tự bước vào cửa.
- Không trả nợ nào, hay không thắp thêm đèn nào, vẫn tới đoạn kết.

### 2.8 Điều khiển

| Việc | Chuột | Bàn phím | Cảm ứng |
|---|---|---|---|
| Đi | bấm hoặc giữ trên tuyết | WASD, phím mũi tên | chạm hoặc giữ trên tuyết |
| Vay | kéo từ nhân vật tới nhà | `Space`, phím đi, `Space` | kéo từ nhân vật tới nhà |
| Vay không cần kéo | nút Borrow, bấm nhà, chốt | như trên | nút Borrow, chạm nhà, chốt |
| Tạm dừng | nút ở góc | `P` hoặc `Esc` | nút ở góc |
| Tắt tiếng | nút ở góc | `M` | nút ở góc |

### 2.9 Dễ tiếp cận

- Tạm dừng, tắt tiếng, âm lượng, giảm chuyển động, chất lượng hình. Tự tạm dừng khi rời tab.
- Giảm chuyển động bật sẵn nếu hệ điều hành yêu cầu.
- Không nháy mạnh. Đèn Giáng sinh sáng tối chậm, dưới 1 lần mỗi giây.
- Không gì quan trọng chỉ có màu hoặc chỉ có tiếng: dấu chân có số, cầu có số đếm và số bước còn nợ, đồng hồ có chữ và vạch, mỗi nhà có biểu tượng riêng và trạng thái bằng hình.
- Chữ sáng trên nền tối, tương phản từ 7:1.

### 2.10 Độ khó và thời lượng

Các con số được chỉnh bằng bot chạy thẳng trên phần luật, mỗi mức 24 ván:

| Người chơi | Số lần vay | Nhà sáng (trên 16) | Bị cầu đâm nhà |
|---|---|---|---|
| Đi 60% thời gian, hay dừng | 3,0 | 14,3 | 3,6 |
| Đi 75% thời gian | 3,0 | 15,5 | 1,2 |
| Đi 90% thời gian | 2,6 | 16,0 | 0,1 |
| Vay mọi nhà, không trả | 15 | 1 | 28 |

Phần chơi thuần dài 3 đến 4 phút với bot. Cộng thời gian đọc, vẽ đường, chuyển đêm, mở đầu và kết thì một người chơi lần đầu mất khoảng 5 đến 7 phút.

## 3. Music

Toàn bộ bằng Web Audio, không có file âm thanh, không dùng giai điệu có sẵn. Mỗi nhạc cụ được tính một lần thành một đoạn mẫu ngắn sau màn chờ, rồi chơi như máy lấy mẫu.

### 3.1 Bài hát của làng

- **Giai điệu:** một điệu valse 8 ô nhịp, Rê trưởng, viết riêng cho game. 32 nốt chia cho 16 nhà, mỗi nhà giữ 2 nốt. Nhà sáng thì hai nốt đó vang lên, nhà tối thì chỗ đó lặng. Hai nốt của nhà mình, trong đó có nốt mở đầu, chỉ vang khi người thắp đèn đã vào nhà, nên trong ba đêm bài hát luôn hụt nốt đầu.
- **Nhà đang nợ** thì hai nốt vang bằng tiếng thuỷ tinh, xa và rỗng. Trả xong mới thành tiếng hộp nhạc.
- **Không lặp nhanh:** giai điệu có ba cách phối hoà âm, xen một đoạn nối 8 ô nhịp do sáo hát để chuông được nghỉ. Một vòng dài 24 ô nhịp, khoảng 40 giây.
- **Đoạn nối luôn dừng ở nốt Mi**, tựa vào nốt Rê mở đầu bài hát. Nốt Rê đó thuộc về nhà mình, nên suốt ba đêm câu nhạc chờ mà không được giải.
- **Dàn nhạc theo đêm:** 22/12 có hộp nhạc, đàn hạc, dàn dây mỏng. 23/12 thêm bè trầm và dây gảy. Đêm Giáng sinh thêm giọng hát và lục lạc. Đoạn kết đủ tất cả. Càng nhiều nhà sáng thì dàn dây càng mở.
- **Khi có cầu lăn gần:** dây trầm chạy nốt móc đơn và trống nỉ gõ theo phách, to dần theo khoảng cách.
- **Khi đang vẽ đường vay:** nhạc chìm xuống như ở dưới tuyết, thả tay thì mở ra.

### 3.2 Tiếng động

| Thứ | Tiếng |
|---|---|
| Bước chân | Gót nén, mũi đẩy: hai cụm hạt tuyết vỡ. 8 bản khác nhau, không bao giờ lặp liền. Trên băng là tiếng gõ rỗng |
| Đường vay | Mỗi bước một nốt trong thang Rê ngũ cung, tính từ vị trí bước đó trên bản đồ. Bóng mờ đi thì câu nhạc vang bằng tiếng thuỷ tinh. Đêm sau bước chân người chơi chơi lại đúng những nốt đó bằng hộp nhạc và đàn hạc |
| Lúc vay | Một hợp âm chạy ngược, và một nốt trầm nặng dần theo số bước nợ |
| Thắp đèn | Tim đèn bén lửa, hai nốt của nhà, dàn dây ấm |
| Gia đình về | Cửa đóng, một tiếng ngân nhỏ. Lại gần nhà có người thì nghe bếp lửa. **Nhà mình không bao giờ có hai tiếng này** cho tới khi người thắp đèn vào nhà |
| Quả cầu | Ba tiếng gõ trầm trước khi lăn. Tiếng rền nặng hơn một nhịp ở mỗi vòng quay, to và sáng dần khi lại gần. Vỡ thì thành chùm đàn hạc đi lên, đâm nhà thì thụp nặng rồi tuyết trên mái trượt xuống |
| Bị tông | Ngã vào tuyết, nhạc đục đi một lúc, vài tiếng chuông nhỏ quay trên đầu |
| Chuông nhà thờ | Nốt Si. Quãng ba thứ của chuông rơi đúng nốt Rê của bài hát, nên nửa đêm không bao giờ chỏi |
| Chuông khăn | Từ đêm Giáng sinh, cứ hai bước chân có một tiếng chuông nhỏ. Bóng mờ nào đeo khăn cũng có |
| Gió | Đọc chung công thức với hình ở 4.1, mỗi tai một đầu làng, nên đợt gió nghe thấy đi từ trái sang phải |
| Suối | Róc rách khi còn chảy, tắt khi đóng băng, trở lại lúc thời gian lùi về đêm 22 |
| Muông thú | Cú gọi thưa ban đêm khi lặng gió, chim nhỏ hót sáng Giáng sinh |
| Xe tuần lộc | Lục lạc rất xa, đi theo vị trí cỗ xe trên trời |
| Nút bấm | Tiếng gỗ nhỏ kèm một nốt hộp nhạc |

**Đoạn kết:** 9 nốt của bóng mờ lúc mở đầu, lần này do người chơi đi ra. Mỗi bước, tiếng hộp nhạc ấm chuyển dần thành tiếng thuỷ tinh của bóng mờ. Trước khi vào nhà mọi tiếng nhạc lùi hết, chỉ còn một nốt Rê, rồi bài hát chạy từ đầu, không còn chỗ hụt.

### 3.3 Nghe không mệt

- Không dùng sóng sin, vuông hay răng cưa trần. Nốt nào cũng có thân gỗ, độ tắt riêng cho từng hoạ âm và hai tai lệch nhau một chút.
- Tiếng nào hay lặp thì có nhiều bản và đổi nhẹ cao độ, âm lượng mỗi lần.
- Nốt càng cao đánh càng nhẹ. Đầu ra hạ bớt phần trên 6,5 kHz.
- Nhạc tự lùi lại khi có tiếng lớn. Đầu ra bo tròn đỉnh, không vỡ tiếng.
- Đo trên một ván bot chơi trọn, âm lượng mặc định 70: khoảng -20 LUFS, đỉnh dưới -4 dBTP. Phần chói từ 2,5 đến 5 kHz trong nhạc đêm Giáng sinh ít hơn bản trước khoảng 6 dB.

## 4. Graphic

- **Góc nhìn:** từ trên xuống, hơi nghiêng. Màn hình ngang thấy trọn làng, màn hình dọc thì camera trượt theo người chơi và theo đường đang vẽ.
- **Bảng màu:** nền đêm xanh; cam ấm cho đèn và cửa sổ; đỏ và xanh thông cho đồ Giáng sinh; trắng xanh nhạt chỉ dành cho những gì vay của ngày mai; viền hồng ở mép phải chỉ dành cho người đến từ sáng 25/12.
- **Tuyết:** mặt tuyết có gờ gió, hạt lấp lánh, bóng đổ xanh dưới trăng. Chân người và cầu để lại rãnh có chiều sâu: nhìn xéo thấy lòng rãnh, mép rãnh tự đổ bóng, tuyết rơi lấp dần. Gió kéo bụi tuyết là là trên mặt. Trả xong nợ hay thắp được đèn thì một vòng sáng chạy ra, hạt tuyết loé lên khi vòng đi qua.
- **Suối:** nước chảy theo dòng, có bọt ở bờ, vòng gợn nơi bông tuyết rơi xuống, và các tảng băng trôi biết chen nhau. Từ đêm hai suối đóng băng, có vết nứt hai lớp và sương muối ở mép.
- **Trời:** trăng lớn có vết tối, sao nhiều cỡ, mây mỏng, cực quang ở màn hình chính. Sáng Giáng sinh chuyển từ cam đào qua hồng tới xanh.
- **Nhà:** bốn kiểu tường (ván gỗ, khung gỗ trát vữa, gỗ tròn, gạch), mỗi nhà một bộ màu tường, cửa, ngói và cánh cửa sổ. Mái là một tấm tuyết dày mép tròn, chỗ tan lộ ngói, mỏng dần quanh ống khói ấm, có băng rủ. Cửa có vòng nguyệt quế, bậc đá và mái hiên, cửa sổ có khung nổi, rèm và bồn cành thông. Khi gia đình về tới, trong cửa sổ có bóng người và cây thông nhỏ, ống khói có khói.
- **Nhân vật:** người thắp đèn mặc áo choàng xanh viền lông, khăn đỏ, mũ len chóp dài, đeo túi tim đèn, cầm sào treo đèn. Dân làng có bốn dáng: bố, mẹ, con lớn, con nhỏ, màu áo theo từng nhà.
- **Nhà tối:** cánh cửa sổ khép, tuyết đọng trước cửa, không khói. Cánh cửa sổ gập đôi, nên lúc mở không che cửa ra vào.
- **Rừng:** ba giống thông dựng từng cành rủ, mỗi cành đội tuyết riêng, thêm một giống nhẹ hơn cho phía xa. Đồi ở chân trời cũng có cây.
- **Tháp chuông:** tường đá xếp hàng, cửa sổ kính màu luôn sáng, kim đồng hồ chạy đúng giờ trong game, chuông lắc khi điểm nửa đêm.
- **Trang trí:** kẹo gậy trước cửa, dây đèn từ tháp chuông qua cây thông tới nhà người thắp đèn, người tuyết, hộp quà. Ở màn mở và màn kết có cỗ xe tuần lộc 3D bay ngang chân trời, chân tuần lộc phi thật.
- **Cây thông lớn:** mỗi nhà sáng thêm một quả châu. Quả châu của nhà mình tối cho tới khi người thắp đèn vào nhà. Ngôi sao trên đỉnh chỉ sáng ở đoạn kết, từ quả cầu tuyết cuối cùng.
- **Ánh sáng theo đoạn:** mỗi đêm một bộ màu, chuyển mượt; sáng Giáng sinh chuyển hồng và vàng. Đèn và cửa sổ tỏa sáng ra xung quanh (bloom), cửa sổ hắt bốn ô sáng xuống tuyết.

### 4.1 Chuyển động

Mọi thứ treo, đứng hay bay đều nghe chung một ngọn gió và chung các đợt chấn động, nên cả làng phản ứng cùng lúc.

| Thứ | Chuyển động |
|---|---|
| Gió | Hơi thở chậm cộng với từng đợt gió đi ngang làng. Cây, dây đèn, khói, tuyết rơi, khăn và đèn lồng cùng đọc một công thức |
| Chấn động | Cầu lăn, đâm nhà, vỡ, người ngã: một làn sóng chạy trên tuyết. Nhà nghiêng, cây lắc, đèn đu đưa, hộp quà nảy lên khi sóng tới nơi |
| Nhà | Đứng trên lò xo: nảy lên khi đèn sáng, lảo đảo và trút tuyết trên mái khi bị đâm. Bóng đèn viền mái sáng lần lượt |
| Đèn lồng | Con lắc thật, vệt sáng trên tuyết đu đưa theo |
| Người thắp đèn | Thân, vạt áo, đầu, tay và đèn là các phần riêng, trễ nhịp nhau. Mũ và khăn là dây có trọng lượng. Có thở, chớp mắt, hơi thở ra khói, ngoái lại khi cầu ở gần. Bị tông thì bay theo cung, lộn một vòng, tiếp đất rồi đứng dậy rũ tuyết |
| Dân làng | Quay mặt theo hướng đi, lắc lư, để lại dấu chân. Đoạn kết đứng quay vào cửa |
| Quả cầu | Run và lùi lấy đà trước khi lăn, nhún theo mặt tuyết, hất tuyết sang hai bên. Vỡ thành cục tuyết biết nảy, lăn và để lại vết lõm |
| Đồ vật | Hộp quà và xe trượt bị chân đẩy đi, bụi cây rung. Thứ cầu cuốn theo thì văng ra, rơi xuống chỗ mới và nằm lại đó |
| Giao diện | Thẻ, nhãn và gợi ý bật ra kiểu lò xo, con số đổi thì nảy một cái |

Khung hình của cảnh 1 và cảnh 6, cùng các manh mối ở 8.5, giữ nguyên. Giảm chuyển động thì tắt rung máy quay, bớt hạt, gió còn 30% và giao diện hiện ngay.

## 5. Kỹ thuật học từ game trước

File tham khảo là một game bể cá 3D của cùng tác giả, cũng làm bằng AI. Chỉ học cách làm. Không lấy cốt truyện, nhân vật, hình, nhạc, màn chơi, lời thoại hay cơ chế. File đó không nằm trong repo và không có đoạn mã nào được chép sang.

| Nhóm | File tham khảo dùng | Áp dụng ở đây |
|---|---|---|
| Render | three.js r188 qua import map từ jsDelivr, `WebGPURenderer`, một trang HTML | Như vậy, nhưng tự chuyển sang WebGL2 khi trình duyệt không có WebGPU |
| Shader | TSL và WGSL, công thức mặt nước dùng chung cho CPU và GPU, texture chi tiết sinh bằng code, lấp lánh theo ô, vết ướt có bộ nhớ | Chỉ TSL. Bờ suối dùng chung công thức cho va chạm và shader. Gợn tuyết và hạt lấp lánh sinh bằng code. Rãnh tuyết là một texture có bộ nhớ |
| Model | Khối bo góc và sứt mẻ, thân tiện theo biên dạng, ống quét theo đường cong, thông dựng từng cành với pháp tuyến toả tròn, tô sáng tối theo độ cao và hướng mặt | Lớp `Kit`: tấm cong, ống quét, thân tiện, hộp bo góc, đệm tuyết. Một vật liệu chung tự vẽ vân gỗ, đá, gạch, len, lông, kẹo, kính theo từng phần. Mã viết mới hoàn toàn |
| Ánh sáng | Hemisphere, Directional có shadow map, bộ màu theo thời điểm nội suy mượt | Trăng đổ bóng, mỗi đêm và sáng Giáng sinh một bộ màu, ánh đèn ấm tính trong shader |
| Vật lý | Bước con cố định cho mọi vật, lực cản theo bình phương vận tốc, lò xo cho vật nổi và cây rong, một xung lực truyền tới mọi vật xung quanh | Bước con 1/90 giây. Gió và sóng chấn động viết hai lần, cho CPU và cho shader, cùng công thức. Lò xo cho nhà, thân người và cầu; con lắc cho đèn; dây điểm nối cho khăn và mũ; vật rắn cho cục tuyết và đồ vật |
| Hiệu ứng | Hạt do GPU tự tính từ một lần ghi, nhiều kiểu hạt, vòng sóng mở nhanh rồi chậm dần, nảy quá đà rồi về chỗ | Năm kiểu hạt: ánh sáng, bụi tuyết có vân, tia kéo dài theo hướng bay, mẩu tuyết biết nằm lại nơi rơi, vòng sáng trên mặt đất |
| Hậu kỳ | Không dùng | Bloom có sẵn trong bộ add-on của three.js, tia nắng, chỉnh màu nhẹ. Không tải được add-on hoặc ở mức Low thì vẽ thẳng, game vẫn chạy |
| Âm thanh | Web Audio thuần, nhiễu nâu qua lọc, node tự huỷ, compressor ở đầu ra, chỉ mở sau thao tác người dùng | Dựng mới: nhạc cụ tính trước thành mẫu (thanh rung, dây gảy, và tiếng ngân dựng từ phổ bằng FFT), hạt tuyết vỡ, phòng vang nuốt âm cao, bộ xếp nhịp cho bài hát của làng |
| Điều khiển | Pointer Events có pointer capture, phân biệt chạm và kéo, camera nội suy theo hàm mũ | Đi, kéo đường, bàn phím vẽ được đường |
| Lưu trạng thái | `localStorage` có phiên bản, làm sạch trước khi đọc, cài đặt để khoá riêng | Lưu ở đầu mỗi đêm |
| Tối ưu | Instancing, hiệu ứng để GPU tự chạy, không cấp phát mỗi khung hình, giảm dần pixel ratio khi máy chậm, biên dịch shader sau màn chờ | Như vậy, viết lại gọn hơn. Thêm: ánh đèn lồng lên vật đứng yên được tính sẵn vào đỉnh, nhà và cây đổ bóng bằng khối thay thế đơn giản, cành ở lưng cây không dựng vì camera không bao giờ thấy, chất lượng Low bỏ băng rủ, củi và dùng giống thông nhẹ. Mặt đất có hai bản shader, bản nhẹ dành cho Low. Trời và mặt đất vẽ sau cùng nên phần bị che không tốn gì. Nhóm hạt nào đang trống thì không vẽ |

## 6. Cấu trúc `index.html`

Các phần có nhãn để tìm nhanh: `[CORE]`, `[PHYS]` gió, sóng chấn động và lò xo dùng chung, `[SIM]` luật chơi thuần, không đụng tới hình, `[SAVE]`, `[AUDIO]`, `[GFX]`, `[SCENE]`, `[HUD]`, `[INPUT]`, `[LOOP]`.

Mọi model nằm trong `[GFX]` và `[SCENE]`: `Kit` và `propMat` ở đầu, `MOVE` là cách từng loại vật uốn theo gió và chấn động, `Strand` là khăn và mũ, `tumble()` là vật rơi, `develop()` là phần hậu kỳ, rồi `village()`, `landmarks()`, `sleigh()`, `bigTree()`, `props()`, `person()`, `villager()`, `ballInit()`. Bảng `BUILD` chọn kiểu tường và màu cho từng nhà.

`[SIM]` chạy theo bước cố định 1/60 giây và bù bước khi khung hình chậm, nên máy yếu vẫn đúng tốc độ. Thêm `?debug` vào địa chỉ để hiện FPS và mở `window.__walk` cho kiểm thử tự động.

---

## 7. Trang itch.io (tiếng Anh)

**Title:** 🟠 I'll Walk It Tomorrow

**Built with:** Claude Code

**Tagline:** Light every home before midnight. When you can't make it, borrow tomorrow's footsteps. Then outrun the snowball.

### Page text

> The last three nights before Christmas. The road is buried in snow, and a family can only find its way home if the lantern by its door is lit. You are the lamplighter, and the church bell rings at midnight.
>
> Some houses are too far. Draw a path to one, and the you of tomorrow walks it tonight. The lantern is lit right now.
>
> Tomorrow night, that same path is waiting for you as numbered footprints, with a snowball standing at the start of it. Walk every step in order before the ball rolls over them. The longer the path you borrowed, the bigger the ball. Leave it unpaid and it comes back bigger still.
>
> Three nights, one Christmas morning, about six minutes.

### How to play

- Walk to a house to light its lantern.
- Too far? Drag a line from yourself to the house. You see how many steps you will owe, and how big the snowball will be, before you let go.
- The next night, walk your footprints in order: 1, 2, 3... Stay ahead of the ball.
- Finish the path and the ball bursts into light. If the ball gets there first it hits the house, the lantern goes out, and what you still owe rolls over to the next night with interest.
- Getting knocked over only costs you a few seconds. There is no game over.
- Look for houses with a candle in the window and a dotted ring: they need you tomorrow. A path that passes them pays for itself.

### Controls

| | Mouse | Keyboard | Touch |
|---|---|---|---|
| Walk | click or hold on the snow | WASD / arrow keys | tap or hold on the snow |
| Borrow a walk | drag from yourself to a house | Space, steer with the movement keys, Space to confirm, Esc to cancel | drag from yourself to a house |
| Borrow without dragging | Borrow button, click a house, confirm | as above | Borrow button, tap a house, confirm |
| Pause | button | P or Esc | button |
| Mute | button | M | button |

The pause menu has volume, reduced motion, graphics quality and restart the night.

### Platforms

Plays in the browser, free, nothing to install. Desktop: current Chrome, Edge, Firefox and Safari. Mobile: current Chrome on Android and Safari on iOS; landscape shows the whole village at once. Uses WebGPU when available and falls back to WebGL 2. Needs an internet connection for the first load.

### How the themes shape the game

**Borrowed Tomorrow.** Borrowing and repaying is the whole game. The benefit (a home lit now) and the price (the exact steps you will owe) are decided in one drag, with the number on screen before you commit. The price is paid in play: the next night you spend your time walking your own line, with something heavy behind you, while new houses wait. The path you draw is also a plan, so borrowing well means drawing a line that tomorrow's you will be glad to walk.

**SNOWBALL.** The debt is the snowball. It starts as big as what you borrowed, grows as it rolls, swallows the footprints you did not reach, picks up whatever stands in its way, and if you let it hit the house it comes back larger the next night. Borrow a lot on Christmas Eve and Christmas morning gets out of control.

### Accessibility

Reduced motion (on automatically if your system asks for it), mute and volume, pause at any time, no flashing. Footprints and snowballs carry numbers, the clock is written out, and every house has its own symbol and a state shown by shape, so nothing depends on colour or sound alone.

### Content notes

None needed. Suitable for all ages. You can be bowled over by a snowball, and you get up again.

### Credits

- Everything in the game (code, visuals, sound, music, text): Claude Code
- Concept, rules and direction: the page author
- Rendering library: [three.js](https://threejs.org) r188 with its bloom add-on, MIT License, loaded from jsDelivr
- Fonts: Almendra and Atkinson Hyperlegible, SIL Open Font License, loaded from Google Fonts

### AI disclosure

This game was built entirely by one AI coding agent, Claude Code. It wrote all the code, and through code it made all the graphics, sound, music and in-game text. No asset packs, no separate AI image or music generators, no hand-made art. The page author gave the concept, the rules and the direction.

### Learned from an earlier game

The author gave Claude Code one of their earlier games, a relaxing 3D aquarium also made with AI, as a technical reference. What carried over is know-how: three.js with node-based shaders, one formula shared by collision and shader, procedural models and textures, synthesised audio, a hardened local save, adaptive resolution, springs and falling bodies integrated in fixed slices, impulses that travel to everything nearby, and particles the GPU moves on its own. All code here is new, and no story, characters, art, music, levels or mechanics were reused.

**Suggested itch settings:** Kind of project: HTML. Viewport 1280 × 720, fullscreen button on, mobile friendly on. Price: free, no payments. Tags: `christmas`, `snow`, `short`, `atmospheric`, `3d`, `touch-friendly`. AI generation disclosure: yes (code, graphics, sound, text).

---

## 8. Kịch bản cốt truyện bản sâu

> **Trạng thái:** cả ba bậc trong bảng 8.8 đã có trong `index.html`. Luật chơi, bản đồ và nhịp ba đêm giữ nguyên. Cốt truyện mục 1 giữ nguyên và được thêm lớp, chỉ vài dòng chữ ở 8.6 bị thay. Mục này nói hết cái kết.
>
> "Nhà mình" ở đây luôn là nhà của người thắp đèn. Chữ trong game là tiếng Anh nên lời thoại để nguyên tiếng Anh.

### 8.1 Bản trước yếu ở đâu

- **Lộ quá sớm.** Ngay lần vay đầu tiên, dòng chữ `That was you, tomorrow.` đã nói bóng mờ là ai. Từ đó tới cuối không còn gì để đoán.
- **Chữ nói thay hình.** `You have seen them before.` và `It was you, all along.` giải thích đúng thứ người chơi vừa tự nhìn thấy.
- **Có một lỗ hổng.** Đèn nhà mình sáng thì hai bóng người chạy về đó rồi thành hình trong cửa sổ, y như mọi nhà khác. Game không bao giờ nói họ là ai. Kịch bản mới biến đúng chỗ này thành manh mối lớn nhất.

### 8.2 Sự thật phía sau

Người thắp đèn lo cho cả làng về nhà, còn chuyện mình về nhà thì khất: để mai. Đèn trước cửa vẫn sáng nên cả làng tưởng người ấy đã về. Thật ra ngôi nhà trống suốt ba đêm. Chỉ đứa nhỏ nhất nhà Bell, nhà gần nhất, nhìn vào cửa sổ và biết.

Đường về chỉ có chín bước. Tối 22/12 đã có người đi hộ. Theo đúng luật của game, ai vay thì người đó trả, không trả thì dồn sang đêm sau. Món này bị khất đêm 23, khất tiếp đêm 24, tới sáng 25 thì hết chỗ khất. Người đi chín bước tối hôm đó là mình của sáng 25.

Cú lật có ba lớp, mở lần lượt:

| Lớp | Người chơi nhận ra | Khi nào |
|---|---|---|
| 1 | Bóng mờ mình vay là mình của ngày mai | Đêm 23 và 24, tự đoán được |
| 2 | Bóng mờ đầu tiên cũng là mình, nhưng của sáng 25 | Chín bước cuối |
| 3 | **Ngọn đèn đó thắp cho mình. Người cuối cùng chưa về nhà là mình, và việc đầu tiên mình làm trong game là quay lưng đi khỏi cửa** | Hai bước sau cùng |

Lớp 1 cố ý dễ đoán, để người chơi yên tâm là đã biết hết. Lớp 3 mới là cú lật chính.

Câu hỏi xuyên suốt là *ai thắp đèn cho người thắp đèn?* Câu này không bao giờ được viết ra trong game.

### 8.3 Nguyên tắc kể

1. **Dạy luật trước, cho thấy ngoại lệ sau.** Đèn sáng, gia đình chạy về, bóng người hiện trong cửa sổ, ống khói có khói. Người chơi thấy chuỗi đó tới 15 lần. Nhà mình là nơi duy nhất đèn sáng mà không có ba thứ sau.
2. **Chữ chỉ nói việc phải làm hoặc con số.** Không dòng nào nói ai là ai, vì sao, hay phải thấy thế nào.
3. **Manh mối nằm ở chỗ người chơi buộc phải nhìn.** Mỗi đêm bắt đầu cách ngọn đèn nhà mình 1,3 bước.
4. **Có tiếng thì có hình.** Manh mối âm thanh nào cũng có một manh mối nhìn được đi kèm.
5. **Vẫn ấm áp.** Không ai mất, không ai gặp nguy hiểm. Nỗi buồn duy nhất là một ngôi nhà sáng đèn mà trống.

### 8.4 Kịch bản từng cảnh

#### Cảnh 0. Màn hình chính

- **Hình:** làng đêm, xe tuần lộc bay ngang chân trời, như hiện tại.
- **Tiếng:** bài hát của làng, đủ 32 nốt. Đây là lần duy nhất nghe trọn bài cho tới cuối game.
- **Người chơi:** bấm `Start walking`. Nhưng người bước đi ngay sau đó không phải mình. Đây là lần vay đầu tiên, và người chơi không biết mình vừa vay.

#### Cảnh 1. Mở đầu, tối 22/12

- **Hình:** cả làng tối. Người thắp đèn đứng trước cửa nhà mình, chưa điều khiển được. Từ phía cây thông, một bóng mờ đi tới. Nó quàng khăn dài, đuôi khăn có chiếc chuông nhỏ. Trăng đêm nay ở bên trái màn hình, nhưng người nó lại có một viền hồng ở mép phải, như có mặt trời mọc ở phía không có gì.
- Nó đi chậm, 1,2 bước mỗi giây. Tới bước 8 nó khựng lại, nhìn quanh ngôi làng tối, rồi mới bước nốt.
- Đèn nhà mình sáng. Bóng mờ quay sang người thắp đèn, nhấc cây đèn lên một lần, rồi tan.
- Cửa sổ vàng ấm. Không ai chạy về. Ống khói không có khói.
- **Tiếng:** gió, chín nốt nhạc, mỗi hai bước một tiếng chuông rất khẽ. Đèn sáng thì hai nốt của nhà mình vang lên.
- **Chữ:** `December 22`. Không gì khác.
- **Còn lại trên tuyết:** chín dấu chân nhạt, không đánh số.

#### Cảnh 2. Đêm 22/12

- **Người chơi:** được điều khiển, thấy vòng sáng ở nhà Star và nhà Bell, và lập tức rời cửa nhà mình. Không ai ép. Cái kết sẽ nhắc lại đúng giây này.
- **Nhà đầu tiên sáng:** gia đình chạy về, bóng người hiện trong cửa sổ, khói bay lên. Chữ: `One lantern, one family home.` Luật đã được nói ra. Từ đây nhà mình là một câu đố nằm ngay trước mắt.
- **Nhà Bell sáng:** bốn người chạy về, đứa nhỏ nhất mặc áo vàng, cầm đèn. Ba người vào nhà. Đứa nhỏ chạy vòng ra góc nhà, nhón chân nhìn sang nhà mình hơn một giây, rồi mới chạy về. Lúc nó dừng có tiếng chuông rất khẽ: chiếc chuông trên khăn sau này.
- **Nhà Fish:** vay lần đầu. Có nét đứt, có quả cầu mờ lớn dần dưới chân, có bóng mờ đi ra. Bóng này không có khăn, không có viền hồng. Ai để ý sẽ thấy: bóng ở mở đầu tới mà không có nét vẽ nào.
- **Nửa đêm:** chuông điểm. Bốn nhà có khói. Nhà mình thì không.

#### Cảnh 3. Đêm 23/12

- **Hình, ngay chỗ xuất phát:** tuyết đã đọng trên bậc cửa nhà mình, không một vết chân người lớn nào đi vào. Một hàng dấu chân trẻ con đi từ nhà Bell tới, đứng lại hai dấu song song dưới cửa sổ, vòng ra cửa, rồi quay về. Trên bậc cửa có một hộp quà.
- **Trả nợ:** dấu chân của đường vay đêm qua sáng lên và có số. Bước lại thì đúng câu nhạc đêm qua vang lên, lần này gần và ấm. Người chơi tự hiểu bóng mờ là mình.
- Nhưng tuyết đêm qua đã lấp hết mọi vết cũ, chỉ chín dấu trước nhà mình vẫn còn. Chúng không sáng, không có số, không có quả cầu nào đứng chờ. Dòng nợ trên màn hình cũng không tính chúng.
- **Vay đêm nay:** bóng mờ đi ra đeo chiếc khăn dài có chuông. Người chơi chưa có chiếc khăn nào như thế.

#### Cảnh 4. Đêm Giáng sinh

- **Hình, ngay chỗ xuất phát:** tuyết ở bậc cửa dày hơn. Quà nhiều hơn, mỗi nhà đang sáng một hộp, chưa hộp nào mở, hộp cũ đã phủ tuyết. Dấu chân trẻ con lần này đi cùng một hàng dấu người lớn.
- Trên cột đèn nhà mình treo một chiếc khăn dài, đuôi khăn có chuông nhỏ.
- **Người chơi:** vừa đi khỏi cột đèn thì khăn đã ở trên cổ. Bước chân kêu *ting*. Mình trông y hệt bóng mờ đầu tiên. Không có dòng chữ nào ở đây.
- **Suy luận sai mà game muốn người chơi có:** "Vậy bóng đầu tiên là mình của đêm nay." Đêm nay trôi qua, và không ai đòi chín bước đó cả.
- **Vay đêm nay:** bóng mờ có khăn và có viền hồng ở mép phải. Đây là lần thứ hai thấy thứ ánh sáng này.
- Chín dấu chân trước nhà rõ hơn đêm qua.

#### Cảnh 5. Rạng sáng 25/12

- **Hình:** mặt trời lên ở bên phải màn hình, người thắp đèn có viền hồng ở mép phải. Ánh sáng trên hai bóng mờ kia là ánh sáng của buổi này. Nếu đêm 24 không vay gì thì cảnh này bị bỏ qua, và ánh sáng đó xuất hiện ở đầu cảnh 6.
- **Người chơi:** trả nốt mọi món. Quả cầu cuối vỡ. Dòng nợ biến mất. Đáng lẽ đã xong.
- Trên bãi tuyết sạch chỉ còn đúng chín dấu chân, bắt đầu sáng lên.

#### Cảnh 6. Chín bước

- **Thẻ:** `December 25` / `Nine steps.` Chỗ vẫn ghi `Click or press any key` lần này ghi `Start walking`, đúng chữ của nút bấm đầu tiên.
- **Hình:** quả cầu đứng sau dấu số 1 to hơn hẳn đoạn đường chín bước. Suốt ba đêm, cầu to nghĩa là phải chạy. Quả này không có số đếm. Nó không đuổi, chỉ lăn theo từng bước mình đi.
- **Người chơi:** đi chậm lại, 1,2 bước mỗi giây, bằng nhịp của bóng mờ. Mỗi bước, thời gian lùi về:

| Bước | Trời và làng | Người thắp đèn |
|---|---|---|
| 1 đến 3 | Màu trời về lại đêm 24. Các nhà của đêm đó tắt dần, bóng người và khói biến theo | Bắt đầu trong suốt |
| 4 đến 6 | Màu đêm 23. Thêm một lượt nhà tắt. Máy quay hạ về đúng khung hình của cảnh 1 | Mờ hơn. Ở cửa nhà mình dần hiện một người |
| 7 và 8 | Màu đêm 22. Nhà cuối cùng tắt, rồi tới chính ngọn đèn nhà mình. Băng trên suối tan. Đồng hồ quay ngược, dừng ở 9:00 | Chỉ còn đường viền, mép phải vẫn hồng |
| Lặng 1,2 giây | Làng tối hẳn. Mọi thứ đã làm trong ba đêm không còn. Dấu số 9 chưa hiện | Người chơi khựng lại, nhìn quanh, đúng như bóng mờ đã làm |
| 9 | Dấu số 9 hiện ra dưới chân cột đèn nhà mình. Bước lên thì đèn sáng | |

- **Khung hình lúc này trùng khít cảnh 1**, các ô chữ trên màn hình cũng đã ẩn. Chỉ khác một điều: người chơi đang là bóng mờ. Người đứng ở cửa không có khăn.
- Nhân vật tự quay sang, nhấc cây đèn lên một lần.
- **Người ở cửa** nhìn ngọn đèn. Nhìn ô cửa sổ vàng. Cửa nhà ngay sau lưng. Rồi quay đi, bước ra giữa làng, về phía máy quay. (Đường tới nhà Star bị quả cầu to chắn.)
- Máy quay đứng yên, để trống khung hình thêm hai giây: ngôi nhà sáng đèn, không có ai.
- **Tiếng:** chín nốt của cảnh 1, cùng nhịp, tiếng hộp nhạc chuyển dần thành tiếng của bóng mờ. Sau đó chỉ còn gió và tiếng chân đi xa dần.
- **Chữ:** không có.

#### Cảnh 7. Hai bước sau cùng

- Quả cầu vỡ. Một làn sáng đi qua làng, các nhà sáng lại lần lượt theo thứ tự 22, 23, 24. Ngôi sao trên cây thông sáng. Trời trở lại sáng Giáng sinh. Nhân vật rõ nét trở lại, đứng **đúng chỗ người kia vừa bỏ đi**.
- Cửa nhà mình hé. Một vệt sáng trải trên tuyết từ cửa tới tận mũi giày.
- **Người chơi được điều khiển lại.** Không dấu chân, không số, không cầu, không đồng hồ, không gợi ý. Lần đầu tiên trong game, trước mặt không có gì phải trả. Đi đâu cũng được, bao lâu cũng được.
- Khi người chơi bước vào cửa: tuyết trên bậc vỡ ra. Trong cửa sổ hiện một bóng người đội mũ nhọn. Ống khói nhà mình có khói, lần đầu tiên. Quả châu cuối cùng trên cây thông sáng lên.
- **Tiếng:** một nốt chuông, Rê. Đó là nốt mở đầu bài hát của làng, và nó thuộc về nhà mình. Suốt ba đêm, vòng giai điệu nào cũng hụt đúng nốt đầu, kể cả khi 15 nhà kia đã sáng hết. Giờ bài hát chạy lại từ đầu, không còn chỗ hụt.

#### Cảnh 8. Kết

- **Hình:** góc máy kết như trước. Đứa nhỏ nhà Bell chạy tới đầu tiên, gõ cửa, và cửa nhà mình mở ra. Rồi từ mỗi nhà đang sáng, một gia đình cầm đèn đi về phía nhà mình, đứng thành hai đám, chừa một lối giữa để luôn thấy ô cửa sổ.
- Họ đi thì cửa sổ nhà họ trống. Ba đêm liền nhà mình là ô cửa sổ sáng duy nhất không có người. Sáng nay nó là ô duy nhất có người.
- Chữ chờ khoảng 8 giây mới hiện, để người chơi kịp nhìn.
- Trong ba đêm người thắp đèn đi tới nhà họ. Sáng nay họ đi tới nhà người thắp đèn.
- **Chữ:** `I walked it.` Đây là câu trả lời cho tên game, *I'll Walk It Tomorrow*. Dưới đó: `Home for Christmas: 16 of 16.` Các thẻ và biểu tượng nhà trong ba đêm chỉ cộng được 15. Nhà thứ 16 là nhà mình.

### 8.5 Gieo và gặt

| Manh mối | Gieo ở | Người chơi thường nghĩ | Gặt ở |
|---|---|---|---|
| Đèn nhà mình sáng, không khói, không bóng người, không tiếng cửa hay bếp lửa | Cảnh 1, rồi cả ba đêm | Người thắp đèn sống một mình | Cảnh 7: người cần về chính là mình |
| Tuyết trên bậc cửa dày dần, quà không ai mở | Cảnh 3, 4 | Đồ trang trí | Cảnh 7: ba đêm không bước vào nhà |
| Đứa nhỏ áo vàng nhìn sang, dấu chân dưới cửa sổ | Cảnh 2, 3 | Trẻ con chạy chơi | Cảnh 8: có người biết từ đầu |
| Khăn dài có chuông | Cảnh 1, bóng vay đêm 23 | Bóng mờ là một người khác | Cảnh 4 |
| Viền hồng ở mép phải | Cảnh 1, bóng vay đêm 24 | Hiệu ứng cho đẹp | Cảnh 5, 6: ánh sáng của sáng 25 |
| Khựng lại ở bước 8 | Cảnh 1 | Hoạt cảnh bị giật | Cảnh 6: vì cả làng vừa tắt |
| Nhấc cây đèn một lần | Cảnh 1 | Lời chào | Cảnh 6: chào chính mình |
| Không có nét vẽ nào gọi bóng đầu tiên | Cảnh 1, so với cảnh 2 | Không để ý | Cảnh 6: nút `Start walking` là lần vay đó |
| Chín dấu chân không bao giờ bị tuyết lấp | Cảnh 1 tới 5 | Vết trang trí, rồi thành câu hỏi | Cảnh 6 |
| Bài hát thiếu nốt đầu, một quả châu không sáng | Cả ba đêm | Còn nhà chưa thắp | Cảnh 7 |
| Rời cửa ngay khi được điều khiển | Cảnh 2 | Chơi thôi | Cảnh 6: nhìn lại từ phía bên kia |
| Các thẻ chỉ cộng được 15 nhà | Cả ba đêm | Không để ý | Cảnh 8: 16 |

Mỗi đêm người chơi loại được một giả thuyết: người khác, rồi mình của đêm 23, rồi mình của đêm 24. Câu trả lời cứ bị dời sang hôm sau, giống hệt cách người thắp đèn dời việc về nhà.

### 8.6 Chữ trên màn hình

| Chỗ | Bản trước | Bây giờ |
|---|---|---|
| Mở đầu | `Someone is out before you.` | bỏ |
| Vay lần đầu | `That was you, tomorrow. The Fish house is lit now, and its steps are waiting.` | `The Fish house is lit. Its 29 steps are waiting.` |
| Thẻ đoạn kết | `One walk left` / `Nine steps. You have seen them before.` | `December 25` / `Nine steps.` / `Start walking` |
| Góc màn hình ở đoạn kết | `One walk left` | `December 25` |
| Gợi ý ở chín bước | `Walk the nine steps.` hiện ngay | giữ câu, chỉ hiện khi đứng yên 8 giây |
| Hai bước cuối | chưa có | `The door is open.`, chỉ hiện khi đứng yên 15 giây |
| Tiêu đề kết | `It was you, all along.` | `I walked it.` |
| Dòng đếm | `All 16 windows are lit. The whole village is home for Christmas.` | `Home for Christmas: 16 of 16.` |

Giữ nguyên `One lantern, one family home.` vì cả cú lật dựa vào luật này, `There is no tomorrow left to borrow from.` vì nó nói chủ đề chứ không lộ kết, và toàn bộ nhãn giá khi vay.

Trang itch.io không đăng ảnh hay lời nào của cảnh 6 tới 8.

### 8.7 Khi người chơi chơi khác đi

- **Đêm 23 không vay:** không thấy bóng nào đeo khăn. Vẫn còn bóng ở mở đầu và chiếc khăn đêm 24, nên vẫn đoán được.
- **Đêm 24 không vay:** bỏ qua rạng sáng như luật hiện tại, vào thẳng cảnh 6 lúc trời đã sáng.
- **Nhà Bell bị mất đèn:** dấu chân trẻ con đi từ mép làng, phía quán trọ. Đứa nhỏ vẫn mang khăn tới và vẫn có mặt ở cảnh 8.
- **Ít nhà sáng:** ít quà hơn, cảnh 6 có ít thứ để mất hơn, cảnh 8 ít người tới hơn. Không bao giờ dưới một người. Dòng đếm ghi đúng số, ví dụ `Home for Christmas: 9 of 16.`
- **Cảnh 7 đi lang thang:** không giới hạn. Đứng yên 40 giây thì nhân vật tự bước vào, nên không bao giờ kẹt.
- **Chơi tiếp từ chỗ lưu:** mọi manh mối suy ra từ số đêm và trạng thái nhà, không cần lưu thêm gì.
- **Giảm chuyển động:** máy quay cắt thẳng. Mỗi nhà tắt dần trong khoảng một giây, không nháy.
- **Tắt tiếng:** chuông khăn có đốm sáng ở đuôi khăn, nốt thiếu có quả châu tối.

### 8.8 Thứ tự làm

Cả ba bậc đã xong. Bảng này giữ lại để tìm nhanh chỗ trong mã.

| Bậc | Việc | Chỗ trong mã | Cỡ |
|---|---|---|---|
| 1 | Nhà mình sáng mà trống: không gọi `sendHome(0)`, giữ `home = false` cho nhà 0 tới cảnh 7 | `V.on` nhánh `lit`, `V.stage` | xong |
| 1 | Chín dấu chân ở lại, rõ dần: dùng loại dấu "đang nợ, chưa tới hạn" đã có, không số | `trails()` | xong |
| 1 | Khăn dài: thêm một phần thân, bật theo đêm cho mình và cho từng loại bóng. Khăn treo trên cột đầu đêm 24 | `person()`, `actors()` | xong |
| 1 | Nhịp 1,2 bước mỗi giây ở cảnh 1 và 6. Trước đó chín bước cuối đi hết trong chưa tới 4 giây, không đủ để thấy thời gian lùi | `S.opening`, `walk()` | xong |
| 1 | Thời gian lùi: đổi bộ màu theo số bước, nhân ánh đèn từng nhà với một mặt nạ, máy quay về góc `opening`, kim đồng hồ quay ngược | `V.on` nhánh `step`, `house()`, `camera()`, đồng hồ trong `landmarks()` | xong |
| 1 | Người ở cửa: chỉ hiện từ bước 4, sau bước 9 thì quay đi. Hoãn cầu vỡ tới lúc đó | `V.watcher`, `balls()` | xong |
| 1 | Cảnh 7: một đoạn mới `home` sau `finale`, kết thúc khi tới cửa | `[SIM]`, `[LOOP]`, bảng `MOOD` và `LAY` | xong |
| 1 | Hình cửa sổ riêng cho nhà mình: một người đội mũ nhọn | bảng hình cửa sổ trong `village()` | xong |
| 1 | Bảng chữ ở 8.6 | `[HUD]`, `[LOOP]` | xong |
| 2 | Tuyết đọng trên bậc: dùng lại đống tuyết của nhà bị cầu đâm, cao dần theo đêm | `mound()` | xong |
| 2 | Hai nốt nhà mình lặng, quả châu của nhà mình tối, tới cảnh 7 | `schedule()`, `bigTree()` | xong |
| 2 | Dấu chân trẻ con: ấn vết nhỏ lên tuyết ở đầu đêm | `V.stage`, `TR.press` | xong |
| 2 | Quà quanh bậc cửa, tối đa 9 hộp, đặt sát tường để không chắn chín bước | `props()` | xong |
| 2 | Viền hồng ở mép phải màn hình cho bóng ở mở đầu và bóng vay đêm 24 | `ghostMat()` | xong |
| 2 | Khựng ở bước 8, nhấc đèn, dấu số 9 hiện chậm | `ghosts()`, `pose()` | xong |
| 2 | Cầu cuối to hơn: khối lượng 6 thành 18 và dừng ở dấu số 6 | `S.startFinale`, `balls()` | xong |
| 3 | Đứa nhỏ dừng lại nhìn sang nhà mình | phần gia đình trong `people()` | xong |
| 3 | Cả làng cầm đèn kéo tới | phần gia đình trong `people()` | xong |

Ba con số cần giữ:

- **Khối lượng 18** là đúng luật lãi sẵn có khi chín bước bị bỏ một đêm (9 + 5 + 4). Bỏ hai đêm ra 27, nhưng cầu cỡ đó rộng hơn khe 1,3 cạnh nhà Bell và sẽ lún vào tường.
- **Dừng ở dấu số 6.** Từ dấu 7 trở đi khe cạnh nhà mình chỉ còn 0,6 đến 1,3, hẹp hơn quả cầu.
- **Hai nốt của nhà mình** trong `TUNE` là nốt số 1 và nốt số 24. Đổi thứ tự `HOUSES` hay công thức chia nốt thì nốt đầu bài sẽ rơi sang nhà khác.

Cần chơi thử với người chưa biết truyện, hỏi hai câu: đêm 23 có ai tưởng phải đi chín dấu chân nhạt kia không, và ở cảnh 7 họ có tự bước vào nhà không.
