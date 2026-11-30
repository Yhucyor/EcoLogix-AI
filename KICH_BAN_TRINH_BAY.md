# 🎯 KỊCH BẢN TRÌNH BÀY ECOLOGIX AI — 8 BƯỚC (8 PHÚT)

> **Tài khoản demo:** manager@ecologix.com / manager123  
> **Link:** https://ecologix-ai-webapp.vercel.app  
> **Chuẩn bị:** Mở sẵn trình duyệt, zoom 100%, full screen (F11)

---

## 👥 4 VAI TRÒ TRONG HỆ THỐNG (RBAC)

> **Tài khoản demo — tất cả dùng mật khẩu `password123`**

| Vai trò | Email | Quyền hạn | Thao tác được phép |
|---------|-------|-----------|-------------------|
| **Manager** | nguyen.van.a@ecologix.vn | READ, WRITE, OPTIMIZE, EXPORT, SETTINGS | Toàn bộ: xem, tạo đơn, chạy VRP, xuất báo cáo, đổi cấu hình |
| **Dispatcher** | thuy.nguyen@abc.com | READ, WRITE_ORDERS, DISPATCH, OPTIMIZE | Tạo/điều phối đơn hàng & xe; **không** xem tài chính, không đổi cấu hình |
| **Auditor** | tuan.tran@ecologix.vn | READ, EXPORT_ESG, FINANCIAL | Chỉ xem & xuất báo cáo ESG/tài chính; **không** tạo đơn, không chạy VRP |
| **Admin** | admin@ecologix.vn | ALL | Mọi quyền + quản lý user, đổi RBAC |

---

## 🎬 KỊCH BẢN DEMO PHÂN VAI TRÒ — 3 PHẦN

### PHẦN A: DEMO MANAGER (người dẫn chính — 5 phút)
### PHẦN B: SWITCH sang DISPATCHER — thấy ngay sự khác biệt (1.5 phút)
### PHẦN C: SWITCH sang AUDITOR — chỉ thấy báo cáo (1 phút)

---

## 🔹 PHẦN A — DEMO MANAGER (`00:00 – 05:00`)

## 🔹 BƯỚC 1 — ĐĂNG NHẬP MANAGER & DASHBOARD (`00:00 – 00:40`)

**Thao tác:** Vào trang đăng nhập → click **"Manager →"** trong mục *Đăng nhập nhanh Tài khoản Demo*

**Nói:**
> *"Hệ thống có 4 vai trò phân quyền rõ ràng. Tôi bắt đầu với vai trò **Manager** — người có toàn quyền vận hành. Ngay trên Dashboard, 4 chỉ số cốt lõi hiện ra tức thời: lượng CO₂ đã giảm, chi phí đã tiết kiệm, số đơn đang vận chuyển và hiệu suất tồn kho."*

**Điểm nhấn:** Lướt tay qua 4 thẻ KPI → biểu đồ xu hướng chi phí → bản đồ tuyến vận chuyển.

---

## 🔹 BƯỚC 2 — KIỂM TỒN KHO & TẠO ĐƠN HÀNG (`00:40 – 01:50`)

> **📌 Bối cảnh:** Khách hàng Bách Hóa Tân Lập Dĩ An gọi điện đặt mua 10 thùng Mì Gói. Manager vào hệ thống: (1) kiểm tra kho có đủ hàng không, (2) tạo đơn hàng bán ra, (3) hệ thống tự trừ tồn kho và đưa đơn vào hàng đợi chờ giao xe.

**Thao tác:**
1. Vào **Quản lý Kho & SKU** → tab **Tồn kho hiện hữu**
2. Chỉ vào **SKU-003 (Mì Gói)** tại **WH-HCM-01**: **qty = 280 thùng**, safety = 112, ROP = 179 *(còn đủ, không cần nhập thêm)*
3. Lướt nhanh tab **✨ AI Đề xuất Nhập Hàng Mới**
4. Sang **Đơn hàng** → **Tạo Đơn Hàng Mới** → điền:
   - Mã đơn: `ORD-DEMO-001`
   - Khách hàng: `Bách Hóa Tân Lập Dĩ An` *(AI gợi ý sản phẩm khách hay đặt)*
   - Kho xuất: `Kho Thủ Đức (WH-HCM-01)`
   - Sản phẩm: `SKU-003`, số lượng `10`
   - Giờ nhận: `08:00 – 11:30`
5. Bấm **Lưu** → đơn trạng thái **PENDING**, tổng khối lượng = 10 × 2,8 kg = **28 kg**
6. Quay lại kho → SKU-003 tại WH-HCM-01 tự giảm **450 → 440 thùng** ✅

**Nói:**
> *"Khách hàng Bách Hóa Tân Lập vừa đặt mua 10 thùng Mì Gói. Trước khi tạo đơn, Manager kiểm tra kho — SKU-003 ở Kho Thủ Đức đang có **450 thùng**, trên ngưỡng an toàn 180, nên đủ hàng để giao. Khi chọn khách, AI gợi ý ngay sản phẩm mà khách này từng đặt trước đó. Sau khi lưu, **hai việc tự động xảy ra**: đơn vào hàng đợi PENDING chờ được xếp lên xe, và tồn kho trừ ngay còn **440 thùng** — không cần nhập tay, không sai sót."*

---

## 🔹 BƯỚC 3 — DỰ BÁO NHU CẦU & AI CHAT (`01:50 – 02:50`)

**Thao tác:**
1. Vào **Điều hành Đội xe → Dự báo nhu cầu AI**
2. Chọn **SKU-003**, kỳ **30 ngày** → chỉ vào biểu đồ LightGBM
3. Bấm tab **Phân tích chi tiết** → chỉ 3 số: **Safety Stock**, **Reorder Point**, **MAPE = 3,1%**
4. Sang **Trợ lý Multi-Agent AI** → gõ (hoặc nói 🎙️):
   - Câu 1: *"Kiểm tra tồn kho SKU-003 tại Kho Thủ Đức"*
   - Câu 2: *"Dự báo 14 ngày cho SKU đó"* ← **không nhắc lại tên hàng**
5. Bấm mở **LangGraph Agent Trace** → thấy luồng: Supervisor → Demand Agent → kết quả

**Nói:**
> *"Mô hình LightGBM dự báo nhu cầu SKU-003 trong 30 ngày với sai số chỉ 3,1%. Điều đặc biệt là Trợ lý AI đa tác tử: tôi hỏi tồn kho trước, rồi hỏi tiếp 'dự báo 14 ngày cho SKU đó' — AI nhớ ngữ cảnh, không cần nhắc lại mã hàng. Đồ thị LangGraph hiển thị minh bạch từng bước suy luận của 6 Agent đang phối hợp."*

---

## 🔹 BƯỚC 4 — TỐI ƯU LỘ TRÌNH VRP (`02:50 – 03:30`)

**Thao tác:**
1. Vào **Tối ưu lộ trình VRP → Điều phối đơn hàng thực tế**
2. Tích chọn 4 đơn: `ORD-DEMO-001`, `ORD-2026-017`, `ORD-2026-013`, `ORD-2026-024`
3. Chọn xe: **51C-892.45 (Diesel 1,5T)** | Thuật toán: **Auto Ensemble** | Bật **Né giờ cấm tải**
4. Chỉ vào: tổng tải **670,5 kg / 1.500 kg**
5. Bấm **Chạy thử AI** → lia chuột theo đường tuyến vẽ trên bản đồ

**Nói:**
> *"Bốn đơn hàng cần giao hôm nay, tổng 670,5 kg trên xe 1,5 tấn. Tôi chọn thuật toán Auto Ensemble — hệ thống chạy song song 3 thuật toán định tuyến, có xét ràng buộc giờ cấm tải nội đô 16 giờ đến 18 giờ, rồi vẽ lộ trình tối ưu lên bản đồ thực tế."*

---

## 🔹 BƯỚC 5 — SO SÁNH HIỆU QUẢ & LƯU TUYẾN (`03:30 – 04:20`)

**Thao tác:**
1. Mở tab **So sánh Thuật toán & Xe Xanh**
2. Chỉ 2 dòng:
   - Baseline FIFO: **117,7 km** | **783.482 đ** | **36,28 kg CO₂** | ❌ 1 điểm trễ giờ
   - EcoLogix AI: **80,8 km** | **547.323 đ** | **25,92 kg CO₂** | ✅ 0 điểm trễ
3. Mở tab **Lịch trình điểm dừng** → chỉ giờ đến 4 điểm (đều đúng khung giờ)
4. Bấm **Lưu tuyến DB** → sang trang Đơn hàng thấy ORD-DEMO-001 chuyển sang **SHIPPING**

**Nói:**
> *"Kết quả: lộ trình AI rút ngắn từ 117,7 km xuống 80,8 km, tiết kiệm 236.000 đồng và giảm 10,36 kg CO₂ cho một chuyến. Quan trọng hơn, 4 trên 4 điểm giao đều đúng khung giờ cam kết với khách — đơn Quận 10 được sắp xếp sau 18 giờ để né giờ cấm tải. Bấm Lưu tuyến, đơn ORD-DEMO-001 lập tức chuyển sang trạng thái đang giao."*

---

## 🔹 BƯỚC 6 — GHÉP CHUYẾN B2B (`04:20 – 05:00`)

**Thao tác:**
1. Vào **Ghép chuyến (Co-loading B2B)**
2. Chọn xe **51C-892.45** ở tuyến chiều về **KCN Long Thành → KCN Sóng Thần, Dĩ An**
3. Chỉ vào lô **Rau củ đóng thùng 1.400 kg** của *Nông sản Long Thành*: AI Match cao, tiết kiệm **385.000 đ (35%)**
4. Bấm **Nhận ghép** → tải trống giảm từ 1.500 kg → **100 kg (lấp đầy 93%)**
5. Bấm **Xem tuyến ghép** → hiện điểm lấy hàng và trả hàng trên bản đồ

**Nói:**
> *"Chiều về, xe chạy rỗng là lãng phí. Sàn ghép chuyến B2B tự động tìm lô hàng Rau củ 1.400 kg của Nông sản Long Thành có cùng hành lang tuyến. AI Match chấm điểm tương thích và đề xuất ghép: chủ hàng tiết kiệm 35% cước phí, xe lấp đầy 93% tải, và tránh thêm 7,49 kg CO₂ so với gửi riêng một chuyến."*

---

## 🔹 BƯỚC 7 — BÁO CÁO ESG & XUẤT PDF/EXCEL (`05:00 – 05:50`)

**Thao tác:**
1. Vào **Báo cáo & ESG** → tab **Báo cáo Tài chính**: xem cơ cấu doanh thu & chi phí
2. Mở tab **Kiểm toán CO₂ theo Xe & Tuyến** → chỉ dòng xe **51C-892.45**: số chuyến, tổng km, CO₂ phát thải, CO₂ tiết kiệm
3. Mở tab **So sánh Xe Xanh** → chỉ bảng Diesel vs Xe điện EV: chi phí giảm **64%**, CO₂ giảm **54%**
4. Bấm **Tải Báo cáo PDF** và **Tải Workbook Excel** → mở nhanh 2 file: hiện bảng biểu tiếng Việt chuyên nghiệp

**Nói:**
> *"Toàn bộ hiệu quả vận hành được tổng hợp tại trang Báo cáo ESG. Hệ thống kiểm toán CO₂ theo từng đầu xe, và bảng so sánh chỉ rõ: nếu chuyển sang xe điện, chi phí giảm 64%, CO₂ giảm 54%, hoàn vốn trong 24 tháng. Báo cáo xuất trực tiếp ra PDF hoặc Excel 3 trang tính chuẩn tiếng Việt để trình ban giám đốc hoặc nộp báo cáo ESG cho đối tác."*

---

## 🔹 BƯỚC 8 — LIVE-CODE & PHÂN QUYỀN (`05:50 – 07:00`)

**Thao tác:**
1. Vào **Cài đặt → Live-Code 15 phút**
2. Chỉ vào 4 ô thông số:
   - Giá xăng: **23.500 đ/lít** | Thuế carbon: **500 đ/kg CO₂**
   - Tải trọng tối đa: **1.500 kg** | Giờ cấm tải: **16:00 – 18:00**
3. **Thay đổi trực tiếp:** Giá xăng → **27.025** (tăng 15%) → bấm **Cập nhật**
4. Quay lại VRP → bấm **Chạy thử AI** → chi phí tăng 547.323 đ → **~580.000 đ**

**Nói:**
> *"BGK hỏi: giá xăng tăng 15% thì sao? Tôi nhập 27.025, bấm cập nhật, chạy lại VRP — kết quả mới ra ngay 2 giây. Đây là Live-Code: thay tham số kinh tế trực tiếp, không cần lập trình."*

---

## 🔹 PHẦN B — SWITCH SANG DISPATCHER (`07:00 – 08:30`)

> **Mục tiêu:** Cho BGK thấy CÙNG hệ thống, nhưng giao diện bị giới hạn rõ rệt

**Thao tác:**
1. Đăng xuất → trang Login → click **"Dispatcher →"** (thuy.nguyen@abc.com)
2. Vào **Cài đặt** → chỉ vào banner vàng: *"🛡 Chế độ chỉ xem (Dispatcher): Chỉ Admin/Manager mới chỉnh được"*
3. Thử bấm nút **"Ghi vào config & Tính lại độ nhạy"** → nút bị `disabled`, mờ đi
4. Sang tab **Phân quyền RBAC** → tất cả dropdown role bị `disabled`
5. Vào **Báo cáo** → **không thấy** tab tài chính chi tiết
6. Vào **Đơn hàng** → vẫn **tạo được đơn hàng mới** (quyền DISPATCH) ✅
7. Vào **VRP** → vẫn **chạy được tối ưu lộ trình** ✅

**Nói:**
> *"Đây là tài khoản Dispatcher — Thùy Nguyễn, nhân viên điều phối đội xe. Cô ấy vào Cài đặt thấy ngay thông báo chế độ chỉ xem: nút Live-Code và phân quyền RBAC đều bị khoá. Nhưng cô ấy vẫn tạo đơn hàng và chạy tối ưu VRP được — đúng với vai trò điều phối thực tế."*

---

## 🔹 PHẦN C — SWITCH SANG AUDITOR (`08:30 – 09:30`)

> **Mục tiêu:** Vai trò chỉ đọc — thấy ESG/tài chính nhưng không can thiệp vận hành

**Thao tác:**
1. Đăng xuất → click **"Auditor →"** (tuan.tran@ecologix.vn)
2. Vào **Báo cáo & ESG** → thấy đầy đủ: chi phí 5 tháng, kiểm toán CO₂, Green Score 95.2% ✅
3. Bấm **Tải Báo cáo PDF** → tải được ✅
4. Thử vào **Tối ưu VRP** → bấm **Chạy thử AI** → thông báo lỗi 403: *"Vai trò 'Auditor' không có quyền"* ❌
5. Thử vào **Đơn hàng → Tạo đơn mới** → form bị disabled ❌
6. Vào **Cài đặt** → banner vàng hiện, mọi nút chỉnh sửa đều mờ ❌

**Nói:**
> *"Auditor — Tuấn Trần, kiểm toán viên ESG. Anh ấy xem và xuất được toàn bộ báo cáo tài chính, kiểm toán CO₂. Nhưng khi thử chạy VRP hay tạo đơn, hệ thống trả về lỗi 403 ngay lập tức — không phải ẩn nút, mà backend thực sự chặn ở API level. Đây là RBAC thực chất, không chỉ là ẩn giao diện."*

---

## 🏁 KẾT THÚC (`09:30 – 10:00`)

**Nói:**
> *"Trong vừa rồi, chúng ta thấy 3 vai trò khác nhau trên cùng một hệ thống: Manager toàn quyền, Dispatcher chỉ vận hành, Auditor chỉ kiểm toán. Và Admin ở cấp cao nhất có thể thay đổi vai trò của bất kỳ ai trong tab Phân quyền RBAC. EcoLogix AI không chỉ tự động hóa 80% quy trình — mà còn đảm bảo đúng người, đúng quyền, đúng thời điểm."*

---

## ⚡ BẢNG TÓM TẮT — TIMELINE HOÀN CHỈNH

| Phần | Nội dung | Thời gian | Vai trò |
|------|----------|-----------|---------|
| **PHẦN A** | Demo nghiệp vụ 7 bước | 00:00 – 07:00 | **Manager** |
| Bước 1 | Dashboard KPIs | 00:00 – 00:40 | Manager |
| Bước 2 | Kiểm kho + Tạo đơn | 00:40 – 01:50 | Manager |
| Bước 3 | Dự báo + AI Chat | 01:50 – 02:50 | Manager |
| Bước 4 | Tối ưu VRP | 02:50 – 03:30 | Manager |
| Bước 5 | So sánh + Lưu tuyến | 03:30 – 04:20 | Manager |
| Bước 6 | Ghép chuyến B2B | 04:20 – 05:00 | Manager |
| Bước 7 | Báo cáo ESG + PDF | 05:00 – 05:50 | Manager |
| Bước 8 | Live-code tham số | 05:50 – 07:00 | Manager |
| **PHẦN B** | Switch → Dispatcher | 07:00 – 08:30 | **Dispatcher** |
| **PHẦN C** | Switch → Auditor | 08:30 – 09:30 | **Auditor** |
| **Kết thúc** | Tổng kết | 09:30 – 10:00 | — |

---

## 🔑 MA TRẬN QUYỀN HẠN — CHI TIẾT

| Chức năng | Manager ✅ | Dispatcher | Auditor | Admin |
|-----------|-----------|------------|---------|-------|
| Xem Dashboard | ✅ | ✅ | ✅ | ✅ |
| Tạo / sửa đơn hàng | ✅ | ✅ | ❌ | ✅ |
| Chạy tối ưu VRP | ✅ | ✅ | ❌ | ✅ |
| Ghép chuyến B2B | ✅ | ✅ | ❌ | ✅ |
| Xem báo cáo tài chính | ✅ | ❌ | ✅ | ✅ |
| Xuất PDF / Excel ESG | ✅ | ❌ | ✅ | ✅ |
| Live-code tham số | ✅ | ❌ | ❌ | ✅ |
| Đổi cấu hình AI Key | ✅ | ❌ | ❌ | ✅ |
| Phân quyền RBAC user | ❌ | ❌ | ❌ | ✅ |

> **Lưu ý kỹ thuật:** RBAC được kiểm tra ở **API level** (backend `require_roles()`), không chỉ ẩn nút UI — Auditor gọi thẳng API VRP vẫn nhận 403.

---

| Chỉ số | Trước | Sau AI | Giảm |
|--------|-------|--------|------|
| Quãng đường (4 đơn) | 117,7 km | 80,8 km | **−31,4%** |
| Chi phí chuyến | 783.482 đ | 547.323 đ | **−30,1%** |
| Phát thải CO₂ | 36,28 kg | 25,92 kg | **−28,6%** |
| Điểm giao trễ giờ | 1/4 | 0/4 | **−100%** |
| Tải trống chiều về | 1.500 kg | 100 kg | **−93,3%** |
| Dự báo MAPE | ~32% | 3,1% | **−90%** |

---

## 🛡️ 3 CÂU HỎI BGK HAY HỎI NHẤT

**❓ "Tại sao dùng LightGBM chứ không phải LSTM?"**
> *LightGBM huấn luyện lại dưới 0,2 giây trên CPU, phù hợp SME không có GPU. MAPE đạt 3,1% — tốt hơn hầu hết LSTM trên dữ liệu tabular ngắn.*

**❓ "AI có tự quyết định không, hay cần người duyệt?"**
> *AI chỉ tạo Proposal ở trạng thái PENDING. Chỉ Manager/Admin mới bấm "Duyệt & Áp dụng". Mọi thao tác ghi vào activity_logs bất biến.*

**❓ "Nếu giá xăng tăng 15%, hệ thống xử lý thế nào?"**
> *Vào Live-Code, nhập 27.025 đ/lít, bấm Cập nhật, chạy lại VRP — kết quả mới trong 2 giây. Toàn bộ chi phí và CO₂ tính lại tự động.*
