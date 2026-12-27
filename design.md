# I'LL WALK IT TOMORROW

Tài liệu thiết kế. Game trình duyệt cho itch.io jam "Borrowed Tomorrow" (được lợi bây giờ, phải trả sau).
Hạn nộp: 20:00 ngày 29/12/2026, giờ Việt Nam.

Repo có đúng 2 file: `design.md` (tài liệu này) và `index.html` (toàn bộ game).

---

## 1. Story

Một làng chài nằm sát bãi triều. Đêm nào thuyền cũng về muộn, và mỗi nhà đi bộ qua bãi cát theo ánh đèn của riêng mình. Người chơi là người thắp đèn. Thắp một chiếc đèn thì một nhà tìm được đường về, và một ô cửa sổ sáng lên.

Bãi rộng, triều nhanh. Có những chiếc đèn không thể đi tới kịp. Khi đó người chơi nhờ "bạn của ngày mai" đi giúp. Bóng ấy đi ngay trong đêm nay, trên mặt cát khô của ngày mai. Đổi lại, đêm mai người chơi phải tự đi đúng con đường đó.

| Đoạn | Chuyện gì xảy ra | Người chơi hiểu gì |
|---|---|---|
| Mở đầu | Một bóng mờ đi 9 bước và thắp chiếc đèn trước cửa nhà người chơi | Có ai đó đã giúp mình trước khi mình kịp làm gì |
| Đêm 1 | Đèn cuối nằm giữa nước. Triều dừng chờ | Có thể nhờ ngày mai |
| Đêm 2 | Dấu chân đánh số nằm sẵn trên cát | Ngày mai đã tới, và nó là mình |
| Đêm 3 | Triều nhanh nhất, nợ dồn về rạng sáng | Càng nhờ nhiều, sáng ra càng bận |
| Rạng sáng | Trả nợ của đêm 3 trước con triều cuối | Không còn đêm nào để lùi |
| Kết | Còn một đoạn 9 bước. Người chơi đi nó và mờ dần đi, trong khi một người đứng ở cửa nhìn theo | Bóng mờ ở mở đầu chính là mình |

Không ai chết, không có game over. Nhà không có đèn thì ngủ lại trên thuyền, cửa sổ tối.

## 2. Gameplay

### 2.1 Vòng chơi

1. Đi trên cát để thắp đèn trước khi triều lên.
2. Đèn nào không kịp thì mượn: kéo một đường từ nhân vật tới đèn. Đèn sáng ngay.
3. Đêm sau, đường đó thành dấu chân đánh số. Đi lại đúng thứ tự trước khi triều phủ.
4. Triều phủ mất một dấu chưa đi: nợ hỏng, đèn đó tắt, cửa sổ nhà đó tối.

Lợi ích ngay và cái giá sau nằm trong cùng một thao tác kéo: nhãn cạnh con trỏ ghi `LIT NOW · you owe 17 steps tomorrow`, con số tăng theo từng bước vẽ.

### 2.2 Sân chơi

- Mặt bãi rộng 29 đơn vị, sâu 18 đơn vị. Làng ở phía trên màn hình, biển ở phía dưới. Triều dâng từ dưới lên nên luôn thấy rõ.
- 1 đơn vị = 1 bước = 1 dấu chân.
- Đường mép nước là một đường lượn tính bằng công thức. Phần logic và shader dùng chung công thức này, nên chỗ nào nhìn thấy nước là chỗ đó bị nước chặn.
- Đường mép nước luôn lùi đều về phía làng, vì vậy người chơi không bao giờ bị cô lập trên một cồn cát. Nước đuổi kịp thì đẩy người chơi lùi nhẹ về bờ.

### 2.3 Mượn

- Chuột hoặc chạm: nhấn vào nhân vật rồi kéo tới đèn, thả ra ở đèn là mượn. Thả chỗ khác là huỷ.
- Bàn phím: `Space` để bắt đầu vẽ, phím đi để kéo đường, tới đèn thì `Space` lần nữa để xác nhận, `Esc` để huỷ.
- Không muốn kéo: bấm nút `Borrow`, chạm vào một chiếc đèn, đọc giá, rồi bấm xác nhận.
- Khi đang vẽ, triều gần như đứng lại (12% tốc độ) để có thời gian cân nhắc.
- Kéo lùi lại theo đường cũ thì đường ngắn lại.
- Đường được vẽ qua cả chỗ đang ngập: bóng mờ đi trên cát khô của ngày mai.
- Một đường dài tối đa 80 bước.

### 2.4 Trả

- Mỗi món nợ là các dấu chân đánh số 1 đến n. Dấu kế tiếp có vòng sáng và số lớn.
- Phải đi đúng thứ tự. Bỏ dở lúc nào cũng được, quay lại đi tiếp từ dấu kế.
- Trên chiếc đèn mượn có thẻ ghi số bước còn nợ, giảm theo từng bước chân. Đây là cách cho thấy "bước chân này nuôi ngọn đèn kia" mà không cần đọc hướng dẫn.
- Đèn đang mượn cháy bằng ngọn lửa rỗng màu nhạt và có vòng đứt nét dưới chân. Trả xong thì thành ngọn lửa đặc màu ấm và vòng liền nét.
- Hai đường nợ chồng lên nhau thì đi một lần trả được cả hai.

### 2.5 Hậu quả trong lối chơi

- Nợ chiếm thời gian của đêm sau, đúng lúc phải thắp đèn mới.
- Cát trong quầng đèn chắc hơn, đi nhanh hơn 35%. Đèn của các đêm trước vẫn còn trên bãi. Nợ hỏng thì đèn tắt, mất luôn quầng sáng và đoạn đi nhanh ở đó.
- Nốt nhạc của đèn đó biến mất khỏi giai điệu nền.
- Cửa sổ nhà đó đóng cánh, tối cho tới hết game.

### 2.6 Chiều sâu

Vị trí đèn của đêm mai hiện mờ trong các vũng nước. Đường mượn vẽ ngang qua đó thì đêm mai vừa trả nợ vừa thắp được đèn. Khi đường đang vẽ đi qua một vũng như vậy, nhãn ghi thêm `passes 1 of tomorrow's lanterns`.

### 2.7 Nhịp từng đêm

| Đoạn | Đèn mới | Thời gian triều | Ghi chú |
|---|---|---|---|
| Mở đầu | 1 đèn nhà mình, do bóng mờ thắp | không có triều | khoảng 20 giây, bỏ qua được |
| Đêm 1 | 4 | triều dâng một đoạn rồi dừng chờ | đèn thứ 4 đứng giữa nước từ đầu |
| Đêm 2 | 5 | 88 giây | nợ đêm 1 nằm sẵn |
| Đêm 3 | 6 | 70 giây, nhanh nhất | nợ đêm này hẹn rạng sáng |
| Rạng sáng | 0 | 66 giây | chỉ trả nợ; không nợ thì bỏ qua |
| Kết | đèn nhà mình | không có triều | 9 bước của mở đầu |

Đêm kết thúc sớm khi mọi đèn đã thắp và không còn nợ. Nếu chỉ còn những đèn không tới được, nút `Let the tide in` cho phép kết thúc đêm luôn.

### 2.8 Không bao giờ kẹt

- Đêm 1 chỉ kết thúc khi đã mượn, và mượn luôn làm được từ bất cứ chỗ nào, bằng mọi thiết bị.
- Đêm 2, đêm 3 và rạng sáng đều có triều, nên luôn tự kết thúc.
- Đoạn kết không có giới hạn thời gian.
- Không trả nợ nào, hay không thắp đèn nào sau đêm 1, vẫn tới được đoạn kết.

### 2.9 Điều khiển

| Việc | Chuột | Bàn phím | Cảm ứng |
|---|---|---|---|
| Đi | bấm hoặc giữ trên cát | WASD, phím mũi tên | chạm hoặc giữ trên cát |
| Thắp đèn | đi tới đèn | đi tới đèn | đi tới đèn |
| Mượn | kéo từ nhân vật tới đèn | `Space`, phím đi, `Space` | kéo từ nhân vật tới đèn |
| Mượn không cần kéo | nút Borrow rồi bấm đèn | như trên | nút Borrow rồi chạm đèn |
| Tạm dừng | nút ở góc | `P` hoặc `Esc` | nút ở góc |
| Tắt tiếng | nút ở góc | `M` | nút ở góc |

### 2.10 Dễ tiếp cận

- Tạm dừng, tắt tiếng, âm lượng, giảm chuyển động, chất lượng hình. Tự tạm dừng khi chuyển tab.
- Giảm chuyển động bật sẵn nếu hệ điều hành yêu cầu.
- Không có nháy mạnh: mọi ánh sáng thay đổi chậm hơn 3 lần mỗi giây.
- Không thông tin nào chỉ có màu hoặc chỉ có tiếng: dấu chân có số, triều có 6 vạch và chữ `Tide 3/6`, đèn có biểu tượng nhà và trạng thái bằng hình (rỗng, đứt nét, đặc, gạch chéo), cửa sổ tối thì cánh cửa khép lại.
- Chữ sáng trên nền tối, tương phản từ 7:1.

## 3. Music

Toàn bộ âm thanh tạo bằng Web Audio, không có file âm thanh.

- **Nền:** triều (nhiễu nâu qua lọc thông thấp, dâng xuống chậm theo nhịp sóng, to dần khi nước lên), gió (nhiễu nâu qua lọc hẹp, tần số trôi chậm).
- **Bước chân:** một tiếng "bẹp" ngắn của cát ướt cộng một tiếng trầm rất nhẹ. Trong nước thì thành tiếng khoả nước.
- **Mỗi đèn thêm một nốt:** 16 đèn, mỗi đèn giữ một nốt trong thang Rê thứ năm âm. Nhạc nền là một vòng lặp chậm, đi qua lần lượt các đèn đang sáng. Đèn tắt thì chỗ đó thành khoảng lặng.
- **Câu nhạc của đường mượn:** mỗi bước của đường đi ra một nốt, tính từ vị trí của bước đó trên bãi (càng gần làng càng cao). Bóng mờ đi thì câu nhạc vang lên nhanh, tiếng xa và mờ. Đêm sau, bước chân người chơi chơi lại đúng những nốt đó, tiếng gần và ấm.
- **Đoạn kết:** 9 nốt của bóng mờ ở mở đầu, lần này do người chơi đi ra.
- Âm thanh chỉ bật sau thao tác đầu tiên của người chơi. Tắt tiếng vẫn chơi được đầy đủ.

## 4. Graphic

- **Góc nhìn:** từ trên xuống, nghiêng khoảng 50 độ, thấy trọn bãi và làng trong một khung hình. Khung hình tự co theo màn hình ngang hoặc dọc.
- **Bảng màu:** xanh đêm và xanh lục lam cho cát, nước, trời; cam ấm chỉ dành cho lửa và cửa sổ; trắng xanh nhạt chỉ dành cho những gì mượn của ngày mai.
- **Cát ướt:** độ ướt theo khoảng cách tới mép nước, vũng nước đọng, phản chiếu thật cảnh phía trên (làng, đèn, trăng), vệt phản chiếu kéo dài của từng ngọn đèn.
- **Triều:** mép nước lượn sóng, bọt trắng đi vào rồi rút ra, cát vừa ngập sẫm màu hơn, sóng nhỏ trên mặt nước.
- **Cọc đo triều:** hai hàng cọc đánh số 1 đến 6 ở hai bên bãi, trùng với 6 vạch trên thanh triều.
- **Nhân vật:** người thắp đèn khoác áo choàng, cầm sào có đèn nhỏ. "Bạn của ngày mai" cùng hình dáng, trong mờ, viền sáng xanh.
- **Làng:** 16 nhà sàn hai hàng, mỗi nhà một cửa sổ, một biểu tượng trùng với biểu tượng trên đèn, khói bếp khi có người về.
- **Ánh sáng theo đoạn:** mỗi đêm một bộ màu, chuyển mượt; rạng sáng chuyển hồng và vàng.

## 5. Phần đã tái sử dụng từ file tham khảo

File tham khảo là một game bể cá 3D của cùng tác giả, cũng làm bằng AI. Chỉ lấy kỹ thuật. Không lấy cốt truyện, nhân vật, hình, nhạc, màn chơi, lời thoại hay cơ chế chơi. File đó không nằm trong repo.

### 5.1 Công nghệ file tham khảo dùng

| Nhóm | Kỹ thuật |
|---|---|
| Render | three.js r188 qua import map từ jsDelivr, `WebGPURenderer`, một trang HTML duy nhất, tắt quản lý màu để phối màu trực tiếp trong không gian hiển thị |
| Shader | TSL và hàm WGSL; sóng tổng nhiều thành phần với độ dốc tính giải tích, CPU và GPU dùng chung công thức; texture chi tiết sinh bằng code; phản xạ Fresnel; lấp lánh theo ô; cát ướt và bọt sóng ở mép nước; tán xạ và khúc xạ |
| Ánh sáng | Hemisphere, Directional có shadow map, đèn phụ; bộ màu theo thời điểm trong ngày được nội suy mượt; ánh sáng hắt giả bằng uniform |
| Âm thanh | Web Audio thuần: nhiễu nâu qua lọc, LFO, nốt một lần tự huỷ node, giới hạn số voice, compressor ở đầu ra, chỉ mở sau thao tác người dùng, tạm ngưng khi ẩn tab |
| Điều khiển | Pointer Events với pointer capture, phân biệt chạm và kéo theo ngưỡng, bàn phím, camera nội suy theo hàm mũ |
| Lưu trạng thái | `localStorage` có phiên bản, làm sạch dữ liệu trước khi đọc, khoá riêng cho cài đặt, bọc try/catch |
| Tối ưu | InstancedMesh, pool hiệu ứng ghi một ô và để GPU tự chạy, không cấp phát mỗi khung hình, giảm dần pixel ratio khi khung hình chậm, đo máy ở lần chạy đầu để chọn mức chất lượng, biên dịch shader trước sau màn chờ, đổi cấu hình bằng uniform |

### 5.2 Áp dụng ở đây

| Kỹ thuật | Dùng trong game này |
|---|---|
| three.js r188, `WebGPURenderer`, TSL, import map | Giữ nguyên. Khác ở chỗ chỉ viết bằng TSL, không dùng WGSL, để tự chuyển sang WebGL2 khi trình duyệt không có WebGPU |
| CPU và GPU chung công thức mặt nước | Đường mép nước của logic và của shader |
| Texture chi tiết sinh bằng code | Gợn cát, bọt, độ dốc sóng nhỏ |
| Mép nước, cát ướt, bọt | Viết mới cho bãi phẳng rộng thay cho hòn đảo nhỏ |
| Shadow map, bộ màu nội suy | Trăng đổ bóng, 4 bộ màu cho 3 đêm và rạng sáng |
| Pool hiệu ứng trên GPU | Vòng nước, đốm sáng, khói bếp |
| Kiến trúc âm thanh | Dựng lại với tiếng triều, gió, bước chân và câu nhạc riêng |
| Lưu trạng thái an toàn | Lưu ở đầu mỗi đêm, cài đặt để khoá riêng |
| Pixel ratio thích ứng, đo máy lần đầu | Giữ cách làm, viết lại gọn hơn |

Không có đoạn mã nào được chép nguyên. Mã trong `index.html` viết mới theo các kỹ thuật trên.

## 6. Cấu trúc `index.html`

Các phần có nhãn để tìm nhanh: `[CORE]` hằng số và hàm nhỏ, `[SAVE]`, `[SIM]` luật chơi thuần, không đụng tới hình, `[AUDIO]`, `[GFX]` shader, `[SCENE]` mô hình, `[HUD]`, `[INPUT]`, `[LOOP]`.

`[SIM]` chạy theo bước cố định 1/60 giây và bù bước khi khung hình chậm, nên máy yếu vẫn chơi đúng tốc độ. Thêm `?debug` vào địa chỉ để hiện FPS và mở `window.__walk` cho kiểm thử tự động.

---

## 7. Trang itch.io (tiếng Anh)

**Title:** I'll Walk It Tomorrow

**Short description (tagline):** Light every lantern before the tide comes in. When you can't make it, tomorrow's you will walk there tonight. Then tomorrow comes.

### Page text

> You are the lamplighter of a fishing village on the tidal flats. Every lantern guides one family home. The tide does not wait.
>
> Some lanterns are too far. Draw a path to one, and the you of tomorrow appears, walks it, and lights it right now. Tomorrow night, that same path is waiting in the sand as numbered footprints, and you have to walk every step of it, in order, before the water takes it.
>
> Three nights, one dawn, about eight minutes.

### How to play

- Walk to a lantern to light it.
- Too far? Drag a line from yourself to the lantern. You see how many steps you will owe before you let go.
- The next night, walk your footprints in order: 1, 2, 3... You can stop and come back.
- If the tide covers a step you have not walked, that lantern goes out and that family's window goes dark. There is no game over.
- Look in the pools: they show where tomorrow's lanterns will stand.

### Controls

| | Mouse | Keyboard | Touch |
|---|---|---|---|
| Walk | click or hold on the sand | WASD / arrow keys | tap or hold on the sand |
| Borrow a walk | drag from yourself to a lantern | Space, steer with the movement keys, Space to confirm, Esc to cancel | drag from yourself to a lantern |
| Borrow without dragging | Borrow button, then click a lantern | as above | Borrow button, then tap a lantern |
| Pause | button | P or Esc | button |
| Mute | button | M | button |

Pause menu: volume, reduced motion, graphics quality, restart the night.

### Platforms

Plays in the browser, free, nothing to install. Desktop: current Chrome, Edge, Firefox and Safari. Mobile: current Chrome on Android and Safari on iOS; landscape gives a larger view. Uses WebGPU when available and falls back to WebGL 2. Needs an internet connection for the first load (three.js comes from a CDN).

### How the theme shapes the game

*Borrowed Tomorrow* is the only verb besides walking. The benefit (a lantern lit now) and the price (the exact steps you will owe) are decided in the same drag of the finger, and the number is on screen before you commit. The price is paid in play, not in a cutscene: the next night you spend tide time walking your own line instead of lighting new lanterns. A debt you do not repay puts out the lantern it bought, along with the light you were walking by, its note in the music and a window in the village. The path you draw is also a plan, so borrowing well means drawing a line that tomorrow's you will be glad to walk.

### Accessibility

Reduced motion (on automatically if your system asks for it), mute and volume, pause at any time, no flashing. Footprints are numbered, the tide has six marked levels, and every lantern has its house's symbol and a state shown by shape, so nothing depends on colour or sound alone.

### Content notes

None needed. The sea takes lanterns, not people: families without a light sleep on their boats. Night-time setting, gentle melancholy.

### Credits

- Game design and direction: the page author
- Code, visuals, sound and text: made with Claude (Anthropic), directed and reviewed by the page author
- Rendering library: [three.js](https://threejs.org) r188, MIT License, loaded from jsDelivr
- No image, font or audio files are used. Everything you see and hear is generated by code.

### AI disclosure

This game was made with generative AI. The author wrote the concept, story outline, core mechanic, rules and acceptance criteria. Claude (Anthropic) wrote the code, the shaders, the procedural models, the sound synthesis, the in-game text and this page, and ran automated playtests. No image, music or voice generators were used.

### Reused technique

The rendering and audio approach comes from the author's earlier browser game, a relaxing 3D aquarium also made with AI: three.js with node-based shaders, a shared CPU/GPU water formula, procedural textures, synthesised audio, a hardened local save and adaptive resolution. No story, characters, art, music, levels, dialogue or mechanics were carried over.

**Suggested itch settings:** Kind of project: HTML. Viewport 1280 × 720, fullscreen button on, mobile friendly on (landscape). Price: free. Tags: `short`, `atmospheric`, `puzzle`, `3d`, `procedural`, `touch-friendly`. AI generation disclosure: yes (code, graphics, sound, text).
