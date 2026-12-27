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
| Mở đầu | nhà mình, do bóng mờ thắp | khoảng 8 giây | người chơi chưa điều khiển |
| 22/12 | 4 | đồng hồ chạy tới 11:58 rồi chờ | nhà thứ 4 ở bên kia suối |
| 23/12 | 5 (2 nhà về muộn) | 80 giây | cầu đầu tiên |
| Đêm Giáng sinh | 6 (3 nhà về muộn) | 76 giây, gấp nhất | nợ đêm này hẹn rạng sáng |
| Rạng sáng | 0 | tới khi mọi cầu lăn xong | không nợ thì bỏ qua |
| Kết | nhà mình | không giới hạn | 9 bước của mở đầu |

Khi không còn việc gì để làm, kim đồng hồ quay nhanh gấp 4 tới lúc gia đình tiếp theo lên đường.

### 2.7 Không bao giờ kẹt

- Đêm đầu chỉ kết thúc khi đã vay, và vay luôn làm được từ mọi chỗ, bằng mọi thiết bị.
- Các đêm sau có đồng hồ. Cầu nào cũng lăn tới cuối đường, nên đêm nào cũng kết thúc.
- Đoạn kết không giới hạn thời gian, quả cầu ở đó không bao giờ đuổi kịp.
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

Toàn bộ bằng Web Audio, không có file âm thanh, không dùng giai điệu có sẵn.

- **Bài hát của làng:** một điệu valse 8 ô nhịp, Rê trưởng, viết riêng cho game, tiếng chuông hộp nhạc. Giai điệu có 32 nốt, chia cho 16 nhà, mỗi nhà giữ 2 nốt. Nhà sáng thì hai nốt đó vang lên, nhà tối thì chỗ đó lặng. Cả làng sáng mới nghe được trọn bài.
- **Đệm:** bè trầm, hợp âm mềm và lục lạc, dày dần theo từng đêm.
- **Câu nhạc của đường vay:** mỗi bước ra một nốt trong thang Rê ngũ cung, tính từ vị trí bước đó trên bản đồ. Bóng mờ đi thì câu nhạc vang nhanh, xa và mờ. Đêm sau bước chân người chơi chơi lại đúng những nốt đó, gần và ấm.
- **Quả cầu:** tiếng rền trầm, to và rõ dần khi lại gần. Vỡ thì thành chùm chuông đi lên, đâm nhà thì thành tiếng thụp nặng.
- **Khác:** gió, tuyết lạo xạo dưới chân, chuông nhà thờ điểm nửa đêm.
- **Đoạn kết:** 9 nốt của bóng mờ lúc mở đầu, lần này do người chơi đi ra.

## 4. Graphic

- **Góc nhìn:** từ trên xuống, hơi nghiêng. Màn hình ngang thấy trọn làng, màn hình dọc thì camera trượt theo người chơi và theo đường đang vẽ.
- **Bảng màu:** nền đêm xanh; cam ấm cho đèn và cửa sổ; đỏ và xanh thông cho đồ Giáng sinh; trắng xanh nhạt chỉ dành cho những gì vay của ngày mai.
- **Tuyết:** mặt tuyết có gờ gió, hạt lấp lánh, bóng đổ xanh dưới trăng. Chân người và cầu để lại rãnh thật trên mặt tuyết, tuyết rơi lấp dần.
- **Nhà:** mái phủ tuyết, dây đèn màu, khói bếp, vòng nguyệt quế, biểu tượng riêng. Khi gia đình về tới, trong cửa sổ có bóng người và cây thông nhỏ.
- **Nhà tối:** cánh cửa sổ khép, tuyết đọng trước cửa, không khói.
- **Tháp chuông:** kim đồng hồ chạy đúng giờ trong game, chuông lắc khi điểm nửa đêm.
- **Trang trí:** kẹo gậy trước cửa, dây đèn từ tháp chuông qua cây thông tới nhà người thắp đèn, người tuyết, hộp quà. Ở màn mở và màn kết có cỗ xe tuần lộc bay ngang chân trời.
- **Cây thông lớn:** mỗi nhà sáng thêm một quả châu. Ngôi sao trên đỉnh chỉ sáng ở đoạn kết, từ quả cầu tuyết cuối cùng.
- **Ánh sáng theo đoạn:** mỗi đêm một bộ màu, chuyển mượt; sáng Giáng sinh chuyển hồng và vàng.

## 5. Kỹ thuật học từ game trước

File tham khảo là một game bể cá 3D của cùng tác giả, cũng làm bằng AI. Chỉ học cách làm. Không lấy cốt truyện, nhân vật, hình, nhạc, màn chơi, lời thoại hay cơ chế. File đó không nằm trong repo và không có đoạn mã nào được chép sang.

| Nhóm | File tham khảo dùng | Áp dụng ở đây |
|---|---|---|
| Render | three.js r188 qua import map từ jsDelivr, `WebGPURenderer`, một trang HTML | Như vậy, nhưng tự chuyển sang WebGL2 khi trình duyệt không có WebGPU |
| Shader | TSL và WGSL, công thức mặt nước dùng chung cho CPU và GPU, texture chi tiết sinh bằng code, lấp lánh theo ô, vết ướt có bộ nhớ | Chỉ TSL. Bờ suối dùng chung công thức cho va chạm và shader. Gợn tuyết và hạt lấp lánh sinh bằng code. Rãnh tuyết là một texture có bộ nhớ |
| Ánh sáng | Hemisphere, Directional có shadow map, bộ màu theo thời điểm nội suy mượt | Trăng đổ bóng, mỗi đêm và sáng Giáng sinh một bộ màu, ánh đèn ấm tính trong shader |
| Âm thanh | Web Audio thuần, nhiễu nâu qua lọc, node tự huỷ, compressor ở đầu ra, chỉ mở sau thao tác người dùng | Dựng mới: gió, bước chân, chuông, cầu tuyết, bộ xếp nhịp cho bài hát của làng |
| Điều khiển | Pointer Events có pointer capture, phân biệt chạm và kéo, camera nội suy theo hàm mũ | Đi, kéo đường, bàn phím vẽ được đường |
| Lưu trạng thái | `localStorage` có phiên bản, làm sạch trước khi đọc, cài đặt để khoá riêng | Lưu ở đầu mỗi đêm |
| Tối ưu | Instancing, hiệu ứng để GPU tự chạy, không cấp phát mỗi khung hình, giảm dần pixel ratio khi máy chậm, biên dịch shader sau màn chờ | Như vậy, viết lại gọn hơn |

## 6. Cấu trúc `index.html`

Các phần có nhãn để tìm nhanh: `[CORE]`, `[SIM]` luật chơi thuần, không đụng tới hình, `[SAVE]`, `[AUDIO]`, `[GFX]`, `[SCENE]`, `[HUD]`, `[INPUT]`, `[LOOP]`.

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
- Rendering library: [three.js](https://threejs.org) r188, MIT License, loaded from jsDelivr
- Fonts: Almendra and Atkinson Hyperlegible, SIL Open Font License, loaded from Google Fonts

### AI disclosure

This game was built entirely by one AI coding agent, Claude Code. It wrote all the code, and through code it made all the graphics, sound, music and in-game text. No asset packs, no separate AI image or music generators, no hand-made art. The page author gave the concept, the rules and the direction.

### Learned from an earlier game

The author gave Claude Code one of their earlier games, a relaxing 3D aquarium also made with AI, as a technical reference. What carried over is know-how: three.js with node-based shaders, one formula shared by collision and shader, procedural textures, synthesised audio, a hardened local save and adaptive resolution. All code here is new, and no story, characters, art, music, levels or mechanics were reused.

**Suggested itch settings:** Kind of project: HTML. Viewport 1280 × 720, fullscreen button on, mobile friendly on. Price: free, no payments. Tags: `christmas`, `snow`, `short`, `atmospheric`, `3d`, `touch-friendly`. AI generation disclosure: yes (code, graphics, sound, text).
