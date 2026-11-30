# 🎯 KỊCH BẢN TRÌNH BÀY ECOLOGIX AI — 8 BƯỚC (8 PHÚT)

> **Tài khoản demo:** manager@ecologix.com / manager123  
> **Link:** https://ecologix-ai-webapp.vercel.app  
> **Chuẩn bị:** Mở sẵn trình duyệt, zoom 100%, full screen (F11)

---

## 🔹 BƯỚC 1 — ĐĂNG NHẬP & DASHBOARD (`00:00 – 00:40`)

**Thao tác:** Vào trang đăng nhập → chọn **"Đăng nhập nhanh: Manager"**

**Nói:**
> *"Người quản lý logistics đăng nhập vào EcoLogix AI. Ngay trên Dashboard, 4 chỉ số cốt lõi hiện ra tức thời: lượng CO₂ đã giảm, chi phí đã tiết kiệm, số đơn đang vận chuyển và hiệu suất tồn kho — tất cả theo thời gian thực."*

**Điểm nhấn:** Lướt tay qua 4 thẻ KPI → biểu đồ xu hướng chi phí → bản đồ tuyến vận chuyển.

---

## 🔹 BƯỚC 2 — KIỂM TỒN KHO & TẠO ĐƠN HÀNG (`00:40 – 01:50`)

**Thao tác:**
1. Vào **Quản lý Kho & SKU** → tab **Tồn kho hiện hữu**
2. Chỉ vào **SKU-003 (Mì Gói)** tại Kho Thủ Đức: **280 thùng** *(kèm ảnh sản phẩm)*
3. Lướt nhanh tab **✨ AI Đề xuất Nhập Hàng Mới**
4. Sang **Đơn hàng** → **Tạo Đơn Hàng Mới** → điền:
   - Mã đơn: `ORD-DEMO-001`
   - Khách hàng: `Bách Hóa Tân Lập Dĩ An`
   - Sản phẩm: `SKU-003`, số lượng `10`
   - Giờ nhận: `08:00 – 11:30`
5. Bấm **Lưu** → quay lại kho thấy SKU-003 tự giảm từ 280 → **270 thùng**

**Nói:**
> *"Tại trang kho, SKU-003 còn 280 thùng. AI đồng thời gợi ý nhập thêm mặt hàng mới dựa trên lịch sử tiêu thụ. Khi tạo đơn hàng mới cho khách Bách Hóa Tân Lập, AI ngay lập tức gợi ý các sản phẩm khách hay đặt. Sau khi lưu, tồn kho tự động trừ còn 270 thùng — không cần nhập tay, không sai sót."*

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
2. Chỉ vào 4 ô thông số đang hiển thị:
   - Giá xăng: **23.500 đ/lít**
   - Thuế carbon: **500 đ/kg CO₂**
   - Tải trọng tối đa: **1.500 kg**
   - Giờ cấm tải: **16:00 – 18:00**
3. **Thay đổi trực tiếp:** Giá xăng → **27.025** (tăng 15%) → bấm **Cập nhật**
4. Quay lại VRP → bấm **Chạy thử AI** lại → chi phí chuyến tăng từ 547.323 đ → **~580.000 đ**
5. Lướt nhanh qua bảng **Phân quyền RBAC** (Admin / Manager / Dispatcher / Auditor)

**Nói:**
> *"Đây là điểm khác biệt lớn nhất: hệ thống được thiết kế cho phép thay đổi tham số kinh tế trực tiếp — không cần lập trình. Giả sử Ban Giám khảo hỏi: giá xăng tăng 15% thì chi phí thay đổi thế nào? Tôi nhập 27.025 đồng, bấm cập nhật, chạy lại VRP — kết quả mới ra ngay sau 2 giây. Hệ thống cũng phân quyền 4 cấp rõ ràng: chỉ Manager trở lên mới duyệt được đề xuất của AI."*

---

## 🏁 KẾT THÚC (`07:00 – 08:00`)

**Nói:**
> *"Trong 7 phút vừa rồi, chúng ta đã đi qua một vòng nghiệp vụ hoàn chỉnh: từ kiểm kho, tạo đơn, dự báo nhu cầu, tối ưu lộ trình, ghép chuyến, xuất báo cáo ESG đến điều chỉnh tham số live. EcoLogix AI không chỉ tự động hóa 80% công việc lập kế hoạch — mà còn gắn mỗi quyết định vận hành với bài toán chi phí và phát thải. Đó là cách chúng em đưa AI vào kinh tế thực tế."*

---

## ⚡ BẢNG TÓM TẮT SỐ LIỆU KÉP ĐỂ NHỚ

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
