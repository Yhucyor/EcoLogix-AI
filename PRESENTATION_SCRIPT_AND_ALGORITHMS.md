# 🌱 ECOLOGIX AI — KỊCH BẢN THUYẾT TRÌNH & QUAY VIDEO CHI TIẾT (MASTER SCRIPT)
> **Cuộc thi:** AI IN ECONOMICS 2026 (HCM-UTE)  
> **Đề án:** EcoLogix AI — Nền tảng Multi-Agent AI Quản lý Kho & Tối ưu Vận tải Xanh cho Doanh nghiệp SMEs  
> **Tổng thời lượng chuẩn:** **08 phút 00 giây** *(Có bản rút gọn 5 phút và mở rộng 10 phút kèm Q&A)*  
> **Link Live Demo:** https://ecologix-ai-webapp.vercel.app/  
> **GitHub Repository:** https://github.com/Yhucyor/EcoLogix-AI  

---

## ⏱️ BẢNG PHÂN BỔ THỜI LƯỢNG (TIMELINE 8 PHÚT CHUẨN)

| Phần | Nội dung | Thời lượng | Mốc thời gian | Hình thức thể hiện |
| :---: | :--- | :---: | :---: | :--- |
| **I** | **Mở đầu & Giới thiệu đội thi** | `00:30` | `00:00 – 00:30` | Quay người nói tại Cổng trường HCM-UTE |
| **II** | **Đặt vấn đề: 3 Nỗi đau của SMEs Logistics** | `01:00` | `00:30 – 01:30` | Quay tại Tòa trung tâm + B-roll kho bãi, kẹt xe, số liệu |
| **III** | **Giải pháp: Kiến trúc 6 AI Agents & Thuật toán** | `01:45` | `01:30 – 03:15` | Voice-over + Motion Sơ đồ kiến trúc + Các màn hình Web |
| **IV** | **Metrics thực nghiệm chứng minh hiệu quả** | `01:00` | `03:15 – 04:15` | Màn hình đối chiếu Baseline FIFO vs EcoLogix + Bảng tổng hợp |
| **V** | **Live Demo Luồng Business Thực tế (8 Bước)** | `03:15` | `04:15 – 07:30` | Quay màn hình thao tác trực tiếp theo câu chuyện doanh nghiệp |
| **VI** | **Kết luận & Thông điệp Logistics Xanh** | `00:30` | `07:30 – 08:00` | Quay người nói + Outro Logo, QR/Link Web & GitHub |

---

## 🎬 CHI TIẾT KỊCH BẢN TỪNG PHÂN CẢNH (SCENE-BY-SCENE)

---

### PHẦN I: MỞ ĐẦU (`00:00 – 00:30` | 30 giây)

- **🎥 Cảnh quay (Visual):**
  - `[00:00 – 00:15]` Cảnh toàn cổng trường Đại học Sư phạm Kỹ thuật TP.HCM (HCM-UTE), zoom nhẹ vào người thuyết trình đứng chính giữa, trang phục lịch sự, thần thái tự tin.
  - `[00:15 – 00:30]` Hạ chữ (Lower-third) góc dưới màn hình: **Tên thành viên – Đại diện Đội EcoLogix AI | Cuộc thi AI IN ECONOMICS 2026**. Chèn hiệu ứng pop-up giao diện trang chủ **EcoLogix AI** bên góc phải.
- **🎙️ Lời thoại ( Chuẩn từng chữ ):**
  > *"Xin kính chào Ban Giám khảo. Em là **[Tên của bạn]**, đại diện cho đội **EcoLogix AI**. Sau đây, em xin trình bày ý tưởng, hệ thống thuật toán và cách thức vận hành của **EcoLogix AI** — nền tảng ứng dụng Trí tuệ nhân tạo đa tác tử và Toán tối ưu trong quản lý kho bãi và điều phối vận tải xanh dành cho các doanh nghiệp vừa và nhỏ tại Việt Nam."*

---

### PHẦN II: GIỚI THIỆU BÀI TOÁN & 3 NỖI ĐAU CỦA DOANH NGHIỆP (`00:30 – 01:30` | 60 giây)

- **🎥 Cảnh quay & Dựng hình (Visual / Edit):**
  - `[00:30 – 00:45]` Người thuyết trình đứng trước bảng hiệu tên trường ở Tòa trung tâm. Khi bắt đầu nhắc đến thực trạng, chuyển cảnh (B-roll) sang hình ảnh xe tải nối đuôi nhau tại TP.HCM, nhân viên kho kiểm hàng thủ công, màn hình Excel chằng chịt và tin nhắn điều xe qua Zalo.
  - `[00:45 – 01:15]` Hiện 3 thẻ đồ họa (Infographic Cards) tương ứng với **3 Nỗi đau lớn**, kèm số liệu vĩ mô có ghi nguồn ở góc dưới:
    - 📌 *Chi phí Logistics Việt Nam chiếm ~16,8% GDP (Báo cáo Logistics Việt Nam - Bộ Công Thương).*
    - 📌 *Tỷ lệ xe tải chạy rỗng chiều về (Empty Backhaul) lên tới 30% – 40%.*
    - 📌 *Rào cản thuế biên giới Carbon châu Âu (EU CBAM) & yêu cầu kiểm toán ESG (ISO 14083).*
  - `[01:15 – 01:30]` Khi đọc **Câu hỏi dẫn**, chuyển mượt (Morph transition) từ cảnh kẹt xe/sổ sách sang màn hình **Dashboard EcoLogix AI** sáng rõ với 4 thẻ KPI xanh lá.
- **🎙️ Lời thoại:**
  > *"Hiện nay, nhiều doanh nghiệp vừa và nhỏ vẫn điều phối kho và đội xe bằng những công cụ rời rạc như bảng tính Excel và nhóm chat Zalo. Khi số lượng đơn hàng còn ít, cách làm này vẫn xoay sở được. Nhưng khi quy mô đơn hàng tăng lên hàng trăm điểm giao mỗi ngày, doanh nghiệp lập tức đối mặt với **ba điểm nghẽn lớn**:*
  >
  > ***Thứ nhất là bài toán dự báo nhu cầu và nhập hàng.*** *Dự đoán cảm tính khiến doanh nghiệp rơi vào cảnh: nhập thiếu thì đứt hàng, mất doanh thu; mà nhập dư thì đọng vốn, tốn phí lưu kho và nguy cơ hàng cận hạn.*
  >
  > ***Thứ hai là điều phối xe vận tải còn thủ công.*** *Người điều phối phải tự chia đơn, tự ước lượng đường đi và canh giờ cấm tải nội đô TP.HCM. Các đơn hàng cùng hành lang tuyến dễ bị bỏ lỡ cơ hội ghép chuyến, đặc biệt là những chuyến xe chạy rỗng chiều về làm lãng phí nhiên liệu nặng nề.*
  >
  > ***Thứ ba là thiếu dữ liệu tổng hợp về chi phí và phát thải $\text{CO}_2$.*** *Doanh nghiệp rất khó đo lường chính xác mỗi chuyến xe tốn bao nhiêu lít dầu, phát thải bao nhiêu kg $\text{CO}_2$ để kiểm soát biên lợi nhuận và lập báo cáo môi trường ESG.*
  >
  > *Vậy câu hỏi đặt ra là: **Làm thế nào để một doanh nghiệp SME — dù không có đội ngũ phân tích dữ liệu chuyên biệt — vẫn có thể dự báo chính xác, điều phối tối ưu, tiết kiệm chi phí và chuyển dịch sang Logistics xanh?** Đó chính là lý do **EcoLogix AI** ra đời."*

---

### PHẦN III: GIẢI PHÁP — KIẾN TRÚC 6 AI AGENTS & HỆ THỐNG THUẬT TOÁN (`01:30 – 03:15` | 105 giây)

- **🎥 Cảnh quay & Dựng hình (Visual / Edit):**
  - `[01:30 – 01:45]` Hiện sơ đồ kiến trúc **LangGraph Multi-Agent System**: Node trung tâm **Supervisor Orchestrator** phát sáng và kết nối lần lượt tới 5 Agent chuyên biệt + cơ sở dữ liệu đám mây phân tán **TiDB Cloud Serverless (33 bảng)**.
  - `[01:45 – 02:02]` **Cắt sang Màn hình 1 (`Dự báo nhu cầu AI`):** Chọn `SKU-003 (Mì Gói Hảo Vị)`, kỳ `30 ngày`. Zoom vào đường dự báo màu xanh lá với dải tin cậy `95% CI`, rồi chuyển qua tab `Phân tích chi tiết` khoanh đỏ 3 chỉ số: **Safety Stock**, **Điểm đặt hàng lại (ROP)** và **MAPE = 3,1%**. Tiếp tục lướt nhanh qua tab **`✨ AI Đề xuất Nhập Hàng Mới`** có hiển thị **ảnh chụp sản phẩm trực quan**.
  - `[02:02 – 02:15]` **Cắt sang Màn hình 2 (`Quản lý Kho & SKU`):** Tab `Tồn kho hiện hữu` với ảnh sản phẩm, nhãn trạng thái `⚠️ Cần nhập` / `An toàn`, và tab giao dịch `Nhập / Xuất / Kiểm kê / Điều chuyển`.
  - `[02:15 – 02:35]` **Cắt sang Màn hình 3 (`Tối ưu lộ trình VRP` & `Sàn Ghép chuyến` & `Vận tải Quốc tế`):** Hiển thị bản đồ đường bộ thực tế **OpenStreetMap / OSRM**, bảng **So sánh Thuật toán & Xe Xanh** (`Auto Ensemble`: Clarke-Wright Savings + 2-Opt/Or-Opt + Simulated Annealing), rồi chuyển sang trang **Ghép chuyến B2B** (điểm `AI Match %`) và **Vận chuyển Đa phương thức Quốc tế** (tính thuế Carbon CBAM).
  - `[02:35 – 02:48]` **Cắt sang Màn hình 4 (`Dashboard Chi phí` & `Báo cáo ESG`):** Biểu đồ xu hướng Chi phí vs Doanh thu và biểu đồ kiểm toán phát thải $\text{CO}_2$.
  - `[02:48 – 03:02]` **Cắt sang Màn hình 5 (`Trợ lý Multi-Agent AI`):** Hiển thị giao diện chat tiếng Việt (hỗ trợ cả **nhập giọng nói Voice AI** và quản lý lịch sử hội thoại như Gemini), mở bung khung **Chuỗi điều phối đồ thị LangGraph** và thẻ **Đề xuất hành động (Action Proposal)** có nút `Duyệt & Áp dụng` / `Từ chối`.
  - `[03:02 – 03:15]` **Cắt sang Màn hình 6 (`Cài đặt & Live-Code 15 phút`):** Hiển thị bảng phân quyền 4 vai trò (`Admin`, `Manager`, `Dispatcher`, `Auditor`), Nhật ký hoạt động và khung **Live-Code 15 phút**.
- **🎙️ Lời thoại (Lồng tiếng theo từng màn hình - Đánh số rõ 6 Agents từ 1 đến 6):**
  > *"Điểm cốt lõi của EcoLogix AI là kiến trúc đa tác tử theo đồ thị trạng thái **LangGraph**, bao gồm **sáu Agent** phối hợp chặt chẽ với nhau (gồm **1 Supervisor Agent điều phối trung tâm** và **5 Agent chuyên môn nghiệp vụ**):*
  >
  > ***Agent thứ nhất là Supervisor Orchestrator Agent (Tác tử Điều phối Trung tâm):*** *Đóng vai trò 'bộ não' tiếp nhận yêu cầu bằng tiếng Việt của người quản lý, phân tích ý định, bóc tách các tham số như mã hàng, kho bãi, khung thời gian, sau đó kích hoạt các Agent chuyên môn phù hợp và tổng hợp thành thẻ đề xuất hành động để người quản lý phê duyệt.*
  >
  > ***Agent thứ hai là Demand Forecasting Agent (Tác tử Dự báo Nhu cầu):*** *Huấn luyện mô hình học máy **LightGBM Regressor** trên chuỗi thời gian lịch sử để dự báo nhu cầu tiêu thụ theo kỳ 7, 14, 30 ngày; tự động tính mức tồn kho an toàn (Safety Stock), điểm đặt hàng lại (ROP), đồng thời phân tích giỏ hàng cũ để **đề xuất nhập các mặt hàng mới tiềm năng kèm hình ảnh trực quan**.*
  >
  > ***Agent thứ ba là Inventory Optimizer Agent (Tác tử Tối ưu Tồn kho):*** *Giám sát tồn kho theo thời gian thực trên toàn bộ hệ thống kho, cảnh báo sớm các mặt hàng chạm ngưỡng an toàn, xử lý đầy đủ nghiệp vụ nhập, xuất, kiểm kê, điều chuyển và tự động trừ tồn kho ngay khi phát sinh đơn hàng.*
  >
  > ***Agent thứ tư là Green Route Planner Agent (Tác tử Định tuyến Vận tải Xanh):*** *Giải bài toán định tuyến vận tải xanh có khung thời gian (**Green CVRPTW**) bám sát mạng lưới đường bộ thực tế **OpenStreetMap và OSRM**. Hệ thống sử dụng cơ chế **Auto Ensemble** chạy đối chiếu các thuật toán **Clarke-Wright Savings, 2-Opt/Or-Opt và Tôi luyện mô phỏng Simulated Annealing** để tìm lộ trình ngắn nhất, né khung giờ cấm tải nội đô và tự động chia tải đa xe. Bên cạnh đó, **Sàn Ghép chuyến B2B** giúp nhà xe tận dụng chuyến chiều về rỗng với thuật toán chấm điểm **AI Match**; cùng module **Vận tải Đa phương thức Quốc tế** hỗ trợ tính cước Incoterms và thuế biên giới Carbon CBAM.*
  >
  > ***Agent thứ năm là Financial Analyst Agent (Tác tử Phân tích Tài chính):*** *Hạch toán chi phí nhiên liệu, lương tài xế, chi phí lưu kho, thuế carbon, tính toán lợi nhuận ròng và thời gian hoàn vốn ROI theo từng phương án điều phối.*
  >
  > ***Và Agent thứ sáu là ESG & Carbon Auditor Agent (Tác tử Kiểm toán Phát thải Carbon):*** *Đo lường lượng phát thải $\text{CO}_2$ theo chuẩn **GHG Protocol Scope 1** trên từng đầu xe và từng tuyến đường, đối chiếu trực diện lượng $\text{CO}_2$ cắt giảm được trước và sau tối ưu, cũng như quy đổi ra số cây xanh hấp thụ tương đương.*
  >
  > *Đặc biệt, toàn bộ 6 Agent này được tích hợp vào **Trợ lý AI tiếng Việt** hỗ trợ cả **ra lệnh bằng giọng nói (Voice AI)**. Chủ doanh nghiệp có thể đặt câu hỏi bằng ngôn ngữ tự nhiên, mở xem từng bước suy luận của cả 6 Agent trên đồ thị LangGraph và chủ động bấm **Duyệt & Áp dụng** hoặc **Từ chối** các thẻ đề xuất điều phối.*
  >
  > *Về nền tảng công nghệ, giao diện được xây dựng bằng **React 18, Tailwind CSS, Chart.js và Leaflet GIS**; phía máy chủ sử dụng **FastAPI** kết nối cơ sở dữ liệu đám mây phân tán **TiDB Cloud Serverless** với 33 bảng dữ liệu cùng cơ chế tự động chuyển đổi dự phòng sang **SQLite** khi mất mạng. Hệ thống phân quyền chặt chẽ 4 vai trò **Admin, Manager, Dispatcher, Auditor**, xuất báo cáo thực **PDF, Excel**, và trang bị chế độ **Live-Code 15 phút** cho phép thay đổi trực tiếp giá xăng, thuế carbon, tải trọng xe và khung giờ cấm tải để tính lại độ nhạy kinh tế ngay lập tức."*

---

### PHẦN IV: METRICS THỰC NGHIỆM CHỨNG MINH HIỆU QUẢ (`03:15 – 04:15` | 60 giây)

> **⚠️ HƯỚNG DẪN CHUẨN BỊ MÀN HÌNH TRƯỚC KHI BẤM MÁY QUAY PHẦN IV:**
> Để bảng `So sánh Thuật toán & Xe Xanh` trên web hiển thị khớp 100% từng con số bên dưới:
> 1. Vào **Đơn hàng & Giao nhận $\rightarrow$ Tạo Đơn Hàng Mới (Trừ Kho)** tạo đơn **`ORD-DEMO-001`**: Khách hàng `Bách Hóa Tân Lập Dĩ An`, Kho xuất `Kho Tổng EcoLogix Thủ Đức Hub`, Sản phẩm `SKU-003`, Số lượng `10`, Giờ nhận `08:00` – `11:30`, Phí ship `180000`.
> 2. Vào **Điều hành Đội xe $\rightarrow$ Tối ưu lộ trình VRP $\rightarrow$ Điều phối đơn hàng thực tế**: Tích chọn đúng 4 đơn **`ORD-DEMO-001`**, **`ORD-2026-017`**, **`ORD-2026-013`**, **`ORD-2026-024`** *(Tổng tải hiện đúng `670,5 kg / 1.500 kg`)*.
> 3. Chọn **`Xe Tải Eco 1.5T #01 (51C-892.45, Diesel)`**, Thuật toán **`Auto Ensemble (Best-of-3 Green VRPTW)`**, bật **`Né giờ cấm tải`**, tắt *Tự động chia tải đa xe*, rồi bấm **`Chạy thử AI`**.
> 4. Mở tab **`So sánh Thuật toán & Xe Xanh`** để quay cận cảnh.

- **🎥 Cảnh quay & Dựng hình (Visual / Edit):**
  - `[03:15 – 03:35]` Quay cận cảnh màn hình **So sánh Thuật toán & Xe Xanh** sau khi bấm `Chạy thử AI` trên ca kiểm chứng gồm 4 đơn giao (`ORD-DEMO-001`, `ORD-2026-017`, `ORD-2026-013`, `ORD-2026-024`) và xe Diesel `51C-892.45`. Chỉ chuột vào dòng **`Baseline (Thứ tự FIFO chưa tối ưu)`** và dòng **`Clarke-Wright Savings + 2-Opt (Đang chọn)`**, đọc từng số, sau đó hiện bảng tổng hợp.
  - `[03:35 – 04:15]` Hiện **Bảng Tổng hợp Metrics Thực Nghiệm** toàn màn hình:

#### 📊 Bảng 1: Bảng Tổng hợp Metrics Đối chiếu (Hiển thị trên Slide / Video)

| Chỉ số đánh giá | Phương án cơ sở (FIFO) | Đề xuất của EcoLogix AI | Mức cải thiện thực tế |
| :--- | :---: | :---: | :---: |
| **Tổng quãng đường (km)** | `117,7 km` | **`80,8 km`** | **Giảm 36,9 km (-31,4%)** |
| **Nhiên liệu Diesel tiêu thụ (Lít)** | `13,54 Lít` | **`9,67 Lít`** | **Tiết kiệm 3,87 Lít (-28,6%)** |
| **Chi phí vận chuyển chuyến xe (đ)** | `783.482 đ` | **`547.323 đ`** | **Giảm 30,1% (Tiết kiệm 236.159 đ)** |
| **Phát thải $\text{CO}_2$ (kg)** | `36,28 kg` | **`25,92 kg`** | **Giảm 28,6% (-10,36 kg $\text{CO}_2$)** |
| **Điểm giao trễ khung giờ** | `1 / 4 điểm` | **`0 / 4 điểm`** | **4/4 điểm đúng khung giờ cam kết** |
| **Cước ghép chuyến chiều về (đ)** | `1.100.000 đ` *(gửi riêng)* | **`715.000 đ`** *(ghép tải)* | **Giảm 35,0% (Tiết kiệm 385.000 đ)** |
| **Tải trống chuyến chiều về (kg)** | `1.500 kg` *(rỗng 100%)* | **`100 kg`** *(còn trống 6,7%)* | **Lấp đầy 1.400 kg (93,3% tải · AI Match 88,7%)** |
| **Doanh thu ròng tăng thêm của nhà xe** | `0 đ` *(chạy rỗng)* | **`+701.603 đ`** *(đã trừ dầu đi vòng 4,96 km)* | **Tránh phát thải thêm 7,49 kg $\text{CO}_2$** |
| **Sai số dự báo LightGBM (MAPE)** | *Dự đoán thủ công* | **`3,1%` (SKU-003, 30 ngày)** | **Độ chính xác ~96,7% (Dự báo 2.828 thùng/30 ngày)** |

#### 📊 Bảng 1B: Kiểm chứng Quy mô Thực tế Đa xe (15 Đơn hàng · Chia tải 3 xe) & Quy mô 100 Điểm giao

> **💡 Trả lời câu hỏi thực tế của Ban Giám Khảo:** *"4 đơn chỉ là ca vi mô để kiểm chứng từng khung giờ dừng trên 1 xe lẻ. Trong thực tế vận hành, khi doanh nghiệp có **15 đơn hàng chờ giao cùng lúc (3.077,6 kg — vượt tải 1 xe 1.500 kg)** hoặc **100 điểm giao toàn vùng TP.HCM – Bình Dương – Đồng Nai (13.465 kg)**, thuật toán **Chia tải Đa xe (Clarke-Wright Multi-Vehicle CVRPTW + Simulated Annealing)** và **K-Means Spatial Clustering** của EcoLogix AI phát huy hiệu quả vượt trội:"*

| Quy mô kiểm chứng | Phương án cơ sở (FIFO) | Đề xuất của EcoLogix AI | Mức cải thiện thực tế |
| :--- | :---: | :---: | :---: |
| **Ca 15 Đơn hàng (`3.077,6 kg` · Chia tải 3 xe: 2 Xe Điện EV + 1 Xe Diesel)** | `314,8 km` · `2.278.826 đ` · `116,80 kg CO₂` *(Quá tải 1 xe, trễ 5 điểm)* | **`223,4 km` · `1.184.561 đ` · `22,07 kg CO₂`** *(0 quá tải, 0 trễ giờ)* | **Giảm 29,0% cự ly (-91,4 km) · Tiết kiệm 48,0% chi phí (1.094.265 đ) · Giảm 81,1% $\text{CO}_2$ (-94,73 kg)** |
| **Chi tiết phân bổ 3 xe của Ca 15 Đơn** | *Dồn 1 tuyến thủ công* | • **Xe Điện EV 1.2T (`50E-128.90`):** 3 đơn nội đô (`632,7 kg`, `29,0 km`, `0 kg CO₂`)<br>• **Xe Điện VinFast-JAC EV (`50E-288.99`):** 5 đơn (`1.179,2 kg`, `127,1 km`, `0 kg CO₂`)<br>• **Xe Tải Diesel 1.5T (`51C-892.45`):** 7 đơn (`1.265,7 kg`, `67,3 km`, `22,07 kg CO₂`) | **Tự động ưu tiên Xe Điện EV vào vùng cấm tải nội đô & cân bằng tải trọng < 90% sức chở** |
| **Ca Stress-Test 100 Điểm giao (`13.465 kg` · TP.HCM – Bình Dương – Đồng Nai)** | `472,0 km` · `5.641.915 đ` · `145,46 kg CO₂` | **`311,4 km` · `1.990.991 đ` · `83,46 kg CO₂`** | **Giảm 34,0% cự ly (-160,6 km) · Tiết kiệm 3.650.924 đ · Giảm 62,0 kg $\text{CO}_2$ (23,1 Lít dầu)** |

---

#### 🔬 Bảng 2: Bóc tách Cơ sở Tính toán Thực tế (Dùng để giải trình sâu khi BGK hỏi chi tiết)

1. **Cơ sở giải thích vì sao quãng đường giảm từ `117,7 km` xuống `80,8 km` (-31,4%):**
   - **Thứ tự FIFO chưa tối ưu (`117,7 km`):** Đi theo thứ tự đơn trong DB (`Kho Thủ Đức` $\rightarrow$ `Quận 5` $\rightarrow$ `Thủ Dầu Một, Bình Dương` $\rightarrow$ `Quận 10` $\rightarrow$ `Dĩ An, Bình Dương` $\rightarrow$ `Kho Thủ Đức`), khiến xe chạy cắt chéo zíc-zắc 2 lần giữa TP.HCM và Bình Dương và làm đơn `ORD-DEMO-001` (Dĩ An) bị trễ khung giờ sáng (`08:00 – 11:30`).
   - **Thứ tự tối ưu EcoLogix AI (`80,8 km` — Thuật toán `Clarke-Wright Savings + 2-Opt`):** Gom cụm Bình Dương giao trước vào buổi sáng rồi vòng về nội đô TP.HCM theo một vòng khép kín duy nhất:
     - **Chặng 1:** `Kho Thủ Đức` $\rightarrow$ `ORD-DEMO-001` (*Bách Hóa Tân Lập Dĩ An*, `28,0 kg`): **`8,0 km`** | Đến **`08:15`** – Rời **`08:30`** *(Khung nhận `08:00 – 11:30`: Đúng giờ)*.
     - **Chặng 2:** `Dĩ An` $\rightarrow$ `ORD-2026-017` (*Kho Bán Buôn Thủ Dầu Một*, `314,0 kg`): **`17,0 km`** | Đến **`09:02`** – Rời **`09:17`** *(Khung nhận `08:00 – 15:30`: Đúng giờ, hạ 314 kg hàng nặng nhất giúp giảm tiêu hao nhiên liệu trên chặng dài về TP.HCM)*.
     - **Chặng 3:** `Thủ Dầu Một` $\rightarrow$ `ORD-2026-013` (*Chuỗi Tạp Hóa Chợ Lớn Quận 5*, `252,1 kg`): **`33,8 km`** | Đến **`10:20`** – Rời **`10:35`** *(Khung nhận `08:00 – 15:30`: Đúng giờ, hoàn tất trước giờ cấm tải nội đô `16:00`)*.
     - **Chặng 4:** `Quận 5` $\rightarrow$ `ORD-2026-024` (*Đại Lý Phân Phối Sư Vạn Hạnh Quận 10*, `76,4 kg`): **`2,6 km`** | Đến **`18:30`** – Rời **`18:45`** *(Khung nhận `18:30 – 21:00`: Đúng giờ và hoàn toàn né khung giờ cấm tải nội đô `16:00 – 18:00`)*.
     - **Chặng 5 (Quay về Depot):** `Quận 10` $\rightarrow$ `Kho Tổng Thủ Đức`: **`19,4 km`** $\Rightarrow$ Tổng cộng: $8,0 + 17,0 + 33,8 + 2,6 + 19,4 =$ **`80,8 km`**.

2. **Cơ sở hạch toán Chi phí (`783.482 đ` $\rightarrow$ `547.323 đ`) và Phát thải $\text{CO}_2$ (`36,28 kg` $\rightarrow$ `25,92 kg`):**
   - Áp dụng đúng bộ tham số kinh tế trong `backend/config.py`: Giá dầu Diesel = **`23.500 đ/Lít`**, Định mức tiêu hao cơ sở = **`11,5 Lít/100km`** *(cộng hệ số tải trọng động)*, Hệ số phát thải = **`2,68 kg CO₂/Lít`**, Chi phí tài xế & khấu hao = **`3.800 đ/km`**, Thuế Carbon = **`500 đ/kg CO₂`**:
   - **Phương án FIFO (`117,7 km`):**
     - Nhiên liệu: $117,7 / 100 \times 11,5 = 13,54\text{ Lít}$ $\Rightarrow$ Tiền dầu: $13,5355 \times 23.500 =$ **`318.084 đ`**
     - Phát thải $\text{CO}_2$: $13,5355 \times 2,68 =$ **`36,28 kg CO₂`** $\Rightarrow$ Chi phí Carbon: $36,28 \times 500 =$ **`18.138 đ`**
     - Tài xế & khấu hao: $117,7 \times 3.800 =$ **`447.260 đ`**
     - **Tổng chi phí FIFO:** $318.084 + 18.138 + 447.260 =$ **`783.482 đ`**.
   - **Phương án EcoLogix AI (`80,8 km`):**
     - Nhiên liệu (có hệ số tải trọng động `11,97 Lít/100km`): **`9,67 Lít`** $\Rightarrow$ Tiền dầu: **`227.323 đ`**
     - Phát thải $\text{CO}_2$: $9,6715 \times 2,68 =$ **`25,92 kg CO₂`** $\Rightarrow$ Chi phí Carbon: **`12.960 đ`**
     - Tài xế & khấu hao: $80,8 \times 3.800 =$ **`307.040 đ`**
     - **Tổng chi phí EcoLogix AI:** $227.323 + 12.960 + 307.040 =$ **`547.323 đ`** *(Tiết kiệm **`236.159 đ`**, giảm **`30,1%`**)*.

3. **Cơ sở tính toán Ghép chuyến chiều về (`DEMO-CL-TRIP-03` + `DEMO-CL-REQ-03`):**
   - Tuyến xe chiều về rỗng `51C-892.45` (`KCN Long Thành` $\rightarrow$ `KCN Sóng Thần, Dĩ An`, trống `1.500 kg`, chiết khấu ghép chuyến `35%`) nhận lô hàng *Rau củ đóng thùng* (`1.400 kg`) của *Nông sản Long Thành*:
   - Quãng đường đi vòng thêm (`Detour`): **`4,96 km`** | Điểm tương thích **`AI Match = 88,7%`**.
   - Cước gửi riêng (`Standalone Cost`): **`1.100.000 đ`** $\rightarrow$ Cước ghép chuyến (`-35%`): **`715.000 đ`** *(Chủ hàng tiết kiệm **`385.000 đ`**)*.
   - Chi phí dầu phát sinh cho `4,96 km` đi vòng của nhà xe: `13.397 đ` $\Rightarrow$ Doanh thu ròng nhà xe thu thêm: $715.000 - 13.397 =$ **`+701.603 đ`**.
   - Lượng $\text{CO}_2$ tránh phát thải nhờ cắt bỏ 1 chuyến xe chạy lẻ: **`7,49 kg CO₂`**.

4. **Cơ sở tính toán Dự báo Nhu cầu LightGBM (`SKU-003`, Kỳ 30 ngày):**
   - Huấn luyện trên chuỗi 60 ngày lịch sử (50 ngày Train, 10 ngày Validation cuối): Sai số tuyệt đối phần trăm trung bình trên tập kiểm định **`MAPE = 3,1%`** (Độ chính xác **`Accuracy = 96,7%`**).
   - Tổng sản lượng dự báo 30 ngày tới: **`2.828 Thùng`** (`94,3 Thùng/ngày`), Tồn kho an toàn **`Safety Stock = 34 Thùng`** ($Z=1,65$, Lead time $L=3$ ngày), Điểm đặt hàng lại **`ROP = 317 Thùng`**.

- **🎙️ Lời thoại Phần IV (Đọc trôi chảy, chuẩn xác từng số):**
  > *"Để đánh giá hiệu quả, nhóm chạy thử hệ thống trên dữ liệu mẫu của web: cùng bốn đơn hàng với tổng tải 670,5 kg và cùng một xe Diesel 51C-892.45, đối chiếu thứ tự giao ban đầu theo FIFO với phương án EcoLogix đề xuất. Kết quả như sau:*
  > - *Quãng đường giảm từ **117,7 km** xuống **80,8 km**, tức giảm **36,9 km**, khoảng **31,4%**; lượng nhiên liệu tiêu thụ giảm từ **13,54 lít** xuống **9,67 lít**.*
  > - *Chi phí vận hành giảm từ **783.482 đồng** xuống **547.323 đồng**, tiết kiệm **236.159 đồng**, tương đương **30,1%**.*
  > - *Phát thải $\text{CO}_2$ giảm từ **36,28 kg** xuống **25,92 kg**, tức giảm **10,36 kg**, khoảng **28,6%**.*
  > - *Số điểm giao trễ giờ giảm từ **1 trên 4** về **0 trên 4**.*
  > - *Ở phần ghép chuyến chiều về, tải trống giảm từ **1.500 kg** còn **100 kg** với điểm tương thích AI Match đạt **88,7%**; cước phí của chủ hàng giảm từ **1.100.000** xuống **715.000 đồng**, tiết kiệm **385.000 đồng** tương đương **35%**, nhà xe thu thêm hơn **701.000 đồng** lợi nhuận ròng, chỉ đi vòng thêm **4,96 km** và ước tính tránh được **7,49 kg $\text{CO}_2$** so với gửi riêng.*
  > - *Về dự báo nhu cầu với LightGBM, sai số **MAPE** của **SKU-003** trong kỳ 30 ngày là **3,1%**, tương ứng độ chính xác **96,7%**.*
  >
  > *Đây là kết quả ước tính trên dữ liệu mẫu của web, chưa phải kết quả triển khai tại doanh nghiệp thực tế. Quãng đường, chi phí, $\text{CO}_2$ và giờ đến sẽ thay đổi khi nguồn đường đi hoặc dữ liệu đầu vào khác đi. Sai số MAPE 3,1% được đánh giá trên 10 ngày cuối của chuỗi lịch sử mẫu 60 ngày. Tuy vậy, kết quả bước đầu cho thấy tiềm năng của hệ thống trong việc tối ưu vận hành, kiểm soát chi phí và giảm phát thải, và là cơ sở để nhóm tiếp tục kiểm chứng với dữ liệu thực tế."*

---

### PHẦN V: DEMO LUỒNG BUSINESS CHÍNH TRÊN WEB (`04:15 – 07:30` | 195 giây)

> **📌 Chuẩn bị trước khi bấm máy quay màn hình:**
> - Tồn kho `SKU-003` tại `Kho Tổng EcoLogix Thủ Đức Hub`: **280 thùng**.
> - Ba đơn `ORD-2026-013`, `ORD-2026-017`, `ORD-2026-024` ở trạng thái **`PENDING`**.
> - Xe tải `51C-892.45` ở trạng thái **`Available` (Sẵn sàng)**.
> - Mở trình duyệt ở chế độ toàn màn hình (`F11`), zoom `100%`.

---

#### 🔹 Bước 1: Đăng nhập & Xem Tổng quan (`04:15 – 04:35` | 20 giây)
- **🖱️ Thao tác quay màn hình:**
  1. Mở trang **Đăng nhập**, bấm chọn vai trò **`Manager`** trong mục *Đăng nhập nhanh Tài khoản Demo*.
  2. Khi vào màn hình **Tổng quan (`Dashboard`)**, di chuột khoanh nhẹ qua 4 thẻ KPI trên cùng: **Giảm $\text{CO}_2$**, **Tiết kiệm chi phí**, **Đang vận chuyển**, **Hiệu suất tồn kho**, và lướt qua biểu đồ *Xu hướng Chi phí vs Doanh thu* cùng *Bản đồ Tuyến Vận Chuyển*.
- **🎙️ Lời thoại:**
  > *"Bây giờ, em xin trình diễn luồng nghiệp vụ thực tế của một doanh nghiệp phân phối hàng tiêu dùng nhanh tại TP.HCM chuẩn bị kế hoạch cho tuần mới. Đầu tiên, người quản lý đăng nhập với vai trò **Manager**. Trên màn hình **Tổng quan**, người quản lý nắm bắt tức thời 4 chỉ số sống còn: tỷ lệ giảm phát thải $\text{CO}_2$, tỷ lệ tiết kiệm chi phí, số đơn đang vận chuyển né giờ cấm tải và hiệu suất tồn kho."*

---

#### 🔹 Bước 2: Kiểm tra tồn kho, Duyệt AI Đề xuất Nhập Hàng Mới & Tạo đơn hàng tự động trừ kho (`04:35 – 05:10` | 35 giây)
- **🖱️ Thao tác quay màn hình:**
  1. Bấm menu **Quản lý Kho & SKU**:
     - Ở tab `📦 Tồn kho hiện hữu`, chỉ chuột vào dòng **`SKU-003`** tại **`Kho Tổng EcoLogix Thủ Đức Hub`** đang hiển thị **`280 Thùng`** (kèm ảnh sản phẩm và các nhãn `⚠️ Cần nhập` / `An toàn`).
     - Bấm sang tab **`✨ AI Đề xuất Nhập Hàng Mới`**: Chỉ vào 6 thẻ mặt hàng mới có **ảnh chụp sản phẩm thực tế**, điểm **`AI Match (89% – 94%)`**, phân tích từ dữ liệu đơn cũ và bấm thử nút **`📥 Duyệt Nhập Kho`** cho 1 mặt hàng mới (hoặc giới thiệu tính năng).
     - Lướt nhanh qua tab **`🏭 Kho bãi`** (có bản đồ định vị kho tự động theo địa chỉ) và **`🔄 Nhập / Xuất / Kiểm kê / Điều chuyển`**.
  2. Chuyển sang menu **Đơn hàng & Giao nhận**, ở khung bên phải **`➕ Tạo Đơn Hàng Mới (Trừ Kho)`**:
     - Mã đơn: nhập **`ORD-DEMO-001`**
     - Khách hàng: chọn **`Bách Hóa Tân Lập Dĩ An`** (ngay bên dưới tự động bật ra khung **✨ AI Đề xuất Hàng hóa từ Lịch sử Đơn cũ** và **📦 Sản phẩm thường đặt kèm - Market Basket** kèm ảnh sản phẩm & nút `✓ Áp dụng vào đơn`).
     - Kho xuất: chọn **`Kho Tổng EcoLogix Thủ Đức Hub`**
     - Sản phẩm: chọn **`SKU-003 - Mì Gói Hảo Vị Tôm Chua Cay (Thùng 30)`**, Số lượng: **`10`**
     - Giờ nhận: **`08:00`** đến **`11:30`**, Phí ship: **`180000`**
  3. Bấm **`Lưu Đơn Hàng`**. Tìm `ORD-DEMO-001` trong bảng để thấy trạng thái **`PENDING`**, bấm **`Xem`** để thấy khối lượng **`28 kg`**.
  4. Quay lại **Quản lý Kho & SKU $\rightarrow$ Tồn kho hiện hữu**, chỉ vào dòng `SKU-003` tại Kho Thủ Đức đã tự động giảm từ `280` xuống **`270 Thùng`**.
- **🎙️ Lời thoại:**
  > *"Tại trang **Quản lý Kho**, mã hàng **SKU-003** ở Kho Tổng Thủ Đức đang có **280 thùng**. Điểm nổi bật ở đây là tab **AI Đề xuất Nhập Hàng Mới**: hệ thống quét hàng trăm đơn hàng lịch sử để gợi ý nhập các loại hàng hóa mới có tỷ lệ mua kèm cao kèm hình ảnh trực quan và nút duyệt nhập kho một chạm. Khi nhận đơn hàng mới, người quản lý sang mục **Đơn hàng**, chọn khách hàng **Bách Hóa Tân Lập Dĩ An** — hệ thống lập tức gợi ý các sản phẩm khách sắp đến kỳ đặt lại và sản phẩm thường mua kèm. Người quản lý tạo đơn **ORD-DEMO-001** gồm **10 thùng SKU-003**, nhận từ **8 giờ đến 11 giờ 30**. Ngay khi lưu, đơn ở trạng thái **PENDING** với tải trọng **28 kg**, và tồn kho tại Kho Thủ Đức tự động trừ còn **270 thùng**."*

---

#### 🔹 Bước 3: Dự báo nhu cầu LightGBM (Nhập CSV & Duyệt PO) + Trợ lý Multi-Agent AI (Voice AI & Lịch sử Chat kiểu Gemini) (`05:10 – 05:45` | 35 giây)
- **🖱️ Thao tác quay màn hình:**
  1. Vào **Điều hành Đội xe $\rightarrow$ Dự báo nhu cầu AI**, chọn **`SKU-003`** và kỳ **`30 ngày`**. Chỉ vào biểu đồ dự báo **LightGBM**, nút **`📥 Nhập CSV lịch sử bán hàng`** và nút **`Phê duyệt lệnh nhập PO`**, rồi bấm tab **`Phân tích chi tiết`** chỉ vào **Safety Stock (34 thùng)**, **Reorder Point (317 thùng)** và **MAPE = 3,1%**, cùng tab **`Dự báo theo khu vực`**.
  2. Chuyển sang menu **Trợ lý Multi-Agent AI**:
     - Chỉ vào cột bên trái **`Lịch sử cuộc trò chuyện`** (giống giao diện Gemini Web: có thể tạo cuộc hội thoại mới, đổi tên hoặc xóa lịch sử chat).
     - Bấm nút **Micro 🎙️ (Voice AI tiếng Việt)** hoặc gõ: **`Kiểm tra tồn kho SKU-003 tại Kho Thủ Đức`** $\rightarrow$ hệ thống tự nhận diện giọng nói và gửi thẳng vào khung chat, trả lời số liệu thực tế.
     - Hỏi tiếp câu thứ 2: **`Dự báo 14 ngày cho SKU đó`** (kiểm chứng khả năng nhớ ngữ cảnh `confirmed_slots` qua các lượt).
     - Bấm mở thanh **`Chuỗi điều phối đồ thị LangGraph (Agent Trace)`** dưới câu trả lời và chỉ vào thẻ **`Đề xuất hành động (Action Proposal)`** có nút **`Duyệt & Áp dụng`** / **`Từ chối`**.
- **🎙️ Lời thoại:**
  > *"Bước tiếp theo là dự báo nhu cầu cho tuần mới. Với mã **SKU-003** trong kỳ 30 ngày, mô hình **LightGBM** cho phép tải thêm file CSV lịch sử bán hàng, tự động tính mức tồn an toàn, điểm đặt hàng lại với sai số **MAPE chỉ 3,1%** và đề xuất duyệt lệnh PO một chạm. Sang **Trợ lý Multi-Agent AI**, giao diện hỗ trợ lưu nhiều cuộc hội thoại độc lập như Gemini và tích hợp **nhận diện giọng nói tiếng Việt**. Khi người quản lý hỏi tồn kho SKU-003 rồi hỏi tiếp **'Dự báo 14 ngày cho SKU đó'**, đồ thị **LangGraph** tự động ghi nhớ ngữ cảnh, hiển thị rõ chuỗi suy luận của 6 Agent và tạo thẻ đề xuất hành động để người quản lý bấm **Duyệt & Áp dụng**."*

---

#### 🔹 Bước 4: Chạy tối ưu lộ trình Green VRP (1 xe, Đa xe 15 đơn & Quy mô 100 điểm) (`05:45 – 06:10` | 25 giây)
- **🖱️ Thao tác quay màn hình:**
  1. Vào **Điều hành Đội xe $\rightarrow$ Tối ưu lộ trình VRP**, tab **`Điều phối đơn hàng thực tế`**.
  2. Tích chọn 4 đơn kiểm chứng: **`ORD-DEMO-001`**, **`ORD-2026-017`**, **`ORD-2026-013`**, và **`ORD-2026-024`** (tổng tải **`670,5 kg / 1.500 kg`**) trên xe **`Xe Tải Eco 1.5T #01 (51C-892.45, Diesel)`**, Thuật toán **`Auto Ensemble`**, bật **`Né giờ cấm tải`**, bấm **`Chạy thử AI`** để xem tuyến đường bám phố thực tế trên bản đồ 7 lớp nền.
  3. *(Mở rộng thực tế 5 giây)*: Có thể tích thêm 15 đơn và bật **`Tự động chia tải đa xe (Clarke-Wright CVRP)`** hoặc bấm qua tab **`🌐 Thực nghiệm 100 điểm TP.HCM - Đồng Nai`** để BGK thấy hệ thống tự động tách tuyến ra 3 xe (ưu tiên Xe Điện EV đi nội đô và Xe Diesel đi ngoại thành).
- **🎙️ Lời thoại:**
  > *"Đến bước điều phối vận tải, người quản lý tích chọn các đơn hàng cần giao bao gồm đơn **ORD-DEMO-001** vừa tạo, tổng tải **670,5 kg** trên xe Diesel **51C-892.45**. Bộ giải **Auto Ensemble** tự động so sánh ba thuật toán định tuyến, né khung giờ cấm tải và vẽ lộ trình bám sát đường bộ thực tế. Khi số lượng đơn tăng lên 15 đơn vượt tải một xe hoặc ở tab thực nghiệm **100 điểm giao**, chế độ **Chia tải đa xe** sẽ tự động tách tuyến cho đội xe điện EV giao nội đô và xe tải lớn giao liên tỉnh."*

---

#### 🔹 Bước 5: Đối chiếu hiệu quả tuyến & Lưu chuyến vào Database (`06:10 – 06:40` | 30 giây)
- **🖱️ Thao tác quay màn hình:**
  1. Mở tab **`So sánh Thuật toán & Xe Xanh`**, đặt con trỏ so sánh dòng **`Baseline (Thứ tự FIFO chưa tối ưu)`** và dòng **`Tối ưu nhất`**: quãng đường từ **`117,7 km`** xuống **`80,8 km`**, điểm trễ từ **`1`** về **`0`**.
  2. Mở tab **`Lịch trình điểm dừng chi tiết`**, chỉ lần lượt giờ đến của 4 điểm:
     - `ORD-DEMO-001` (Dĩ An): **`08:15`**
     - `ORD-2026-017` (Thủ Dầu Một): **`09:02`**
     - `ORD-2026-013` (Quận 5): **`10:20`**
     - `ORD-2026-024` (Quận 10): **`18:30`** *(sau giờ cấm tải 16:00–18:00)*
  3. Quay lại tab **`Điều phối đơn hàng thực tế`**, bấm **`Lưu tuyến DB`**. Mở **`Lịch sử tuyến đã lưu`** thấy mã tuyến mới, rồi sang **Đơn hàng & Giao nhận** tìm `ORD-DEMO-001` đã tự chuyển sang trạng thái **`SHIPPING`**.
- **🎙️ Lời thoại:**
  > *"Bảng đối chiếu cho thấy lộ trình tối ưu đã rút ngắn quãng đường từ **117,7 km** xuống **80,8 km**, tiết kiệm **236.159 đồng** và giảm **10,36 kg $\text{CO}_2$**. Lịch trình chi tiết đảm bảo cả 4 điểm đều đến đúng khung giờ khách nhận: đơn Dĩ An giao lúc 8 giờ 15, Thủ Dầu Một lúc 9 giờ 02, Quận 5 lúc 10 giờ 20 và đơn Quận 10 được sắp xếp giao lúc 18 giờ 30 để né khung giờ cấm tải 16 đến 18 giờ. Khi bấm **Lưu tuyến**, lộ trình được ghi vào cơ sở dữ liệu và đơn **ORD-DEMO-001** tự động chuyển sang trạng thái đang giao (**SHIPPING**)."*

---

#### 🔹 Bước 6: Ghép chuyến chiều về rỗng trên Sàn B2B (`06:40 – 07:02` | 22 giây)
- **🖱️ Thao tác quay màn hình:**
  1. Mở menu **Ghép chuyến (Co-loading B2B)**, chọn xe **`51C-892.45`** ở tuyến chiều về **`KCN Long Thành → KCN Sóng Thần, Dĩ An`**.
  2. Ở danh sách gợi ý ghép hàng bên dưới, chỉ vào lô **`Rau củ đóng thùng`** của *Nông sản Long Thành*, khối lượng **`1.400 kg`**, điểm **`AI Match`** cao và mức tiết kiệm **`385.000 đ (35%)`**.
  3. Bấm **`Nhận ghép đơn này lên xe`**, chỉ vào tải trống của xe giảm từ `1.500 kg` xuống còn **`100 kg`**, rồi bấm **`Xem tuyến ghép`** để hiện điểm lấy hàng và điểm trả hàng trên bản đồ.
- **🎙️ Lời thoại:**
  > *"Để khắc phục tình trạng xe chạy rỗng chiều về, trên trang **Ghép chuyến B2B**, thuật toán **AI Match** tự động gợi ý lô hàng **Rau củ đóng thùng 1.400 kg** của Nông sản Long Thành có lộ trình tương thích trên trục Long Thành về Dĩ An. Nhờ ghép chuyến, chủ hàng tiết kiệm được **385.000 đồng** tương đương **35% cước phí**, xe chỉ đi vòng thêm **4,96 km**, giúp cắt giảm **7,49 kg $\text{CO}_2$** và tận dụng tải trọng xe đến hơn **93%**."*

---

#### 🔹 Bước 7: Kiểm toán Tài chính, ESG & Xuất báo cáo PDF / Excel (`07:02 – 07:20` | 18 giây)
- **🖱️ Thao tác quay màn hình:**
  1. Vào menu **Báo cáo & ESG**, mở tab **`Báo cáo Tài chính`** xem cơ cấu doanh thu & chi phí.
  2. Mở tab **`Kiểm toán CO₂ theo Xe & Tuyến`**, chỉ vào dòng xe **`51C-892.45`** với số chuyến, tổng cự ly, $\text{CO}_2$ phát thải và $\text{CO}_2$ tiết kiệm.
  3. Quay về tab **`Tổng quan ESG & Kinh tế`**, bấm **`Tải Báo cáo PDF`** và **`Tải Workbook Excel (.xlsx)`**, mở nhanh 2 file vừa tải xuống để BGK thấy bảng biểu tiếng Việt định dạng chuyên nghiệp (3 sheet Excel: Tài chính, ESG, Đội xe).
- **🎙️ Lời thoại:**
  > *"Cuối chu trình, toàn bộ kết quả vận hành được tổng hợp tại trang **Báo cáo & ESG**. Người quản lý theo dõi chi tiết cơ cấu chi phí, kiểm toán lượng $\text{CO}_2$ phát thải và tiết kiệm được trên từng đầu xe như xe **51C-892.45**, sau đó xuất trực tiếp báo cáo **PDF** hoặc **Excel Workbook 3 trang tính** chuẩn tiếng Việt để trình ban giám đốc và cung cấp cho đối tác."*

---

#### 🔹 Bước 8: Thông báo, Phân quyền RBAC & Chế độ Live-Code 15 Phút (`07:20 – 07:30` | 10 giây)
- **🖱️ Thao tác quay màn hình:**
  1. Bấm biểu tượng **Chuông thông báo 🔔** trên thanh Header, lọc tab `Cảnh báo`.
  2. Mở menu **Cài đặt & Live-Code**, lướt qua bảng **`Phân quyền RBAC`**, **`Nhật ký hoạt động (Activity Logs)`** và dừng ở thẻ **`15 Phút Live-Code`** (chỉ vào 4 ô: Giá xăng dầu, Thuế Carbon, Tải trọng tối đa, Khung giờ cấm tải).
- **🎙️ Lời thoại:**
  > *"Hệ thống cũng ghi nhận đầy đủ cảnh báo thời gian thực, phân quyền RBAC 4 cấp kèm nhật ký kiểm toán, và tích hợp bảng **Live-Code 15 phút** cho phép điều chỉnh tức thời giá nhiên liệu, thuế carbon hay khung giờ cấm tải khi điều kiện thị trường thay đổi."*

---

### PHẦN VI: KẾT LUẬN & THÔNG ĐIỆP (`07:30 – 08:00` | 30 giây)

- **🎥 Cảnh quay & Dựng hình (Visual / Edit):**
  - `[07:30 – 07:48]` Quay lại hình ảnh người thuyết trình (hoặc Split-screen vừa người thuyết trình vừa giao diện tổng quan EcoLogix AI).
  - `[07:48 – 08:00]` Màn hình kết (Outro Card):
    - **Logo & Tên đội:** **EcoLogix AI Team**
    - **Slogan:** *"Tối ưu vận hành hôm nay — Hướng đến Logistics xanh ngày mai"*
    - **Live Web App:** `https://ecologix-ai-webapp.vercel.app/` (kèm mã QR Code để BGK quét trải nghiệm ngay trên điện thoại/laptop)
    - **GitHub:** `https://github.com/Yhucyor/EcoLogix-AI`
- **🎙️ Lời thoại:**
  > *"Kính thưa Ban Giám khảo, **EcoLogix AI** không chỉ dừng lại ở việc giúp doanh nghiệp dự báo nhu cầu, quản lý tồn kho hay tìm đường đi ngắn nhất, mà quan trọng hơn là gắn kết từng quyết định vận hành hằng ngày với bài toán tiết kiệm chi phí và giảm phát thải bền vững.*
  >
  > *Với **EcoLogix AI**, chúng em mong muốn mang đến một công cụ thực tiễn, dễ tiếp cận, giúp các doanh nghiệp vừa và nhỏ Việt Nam từng bước chuyển mình sang mô hình **Logistics thông minh và xanh hóa**.*
  >
  > ***EcoLogix AI — Tối ưu vận hành hôm nay và hướng đến Logistics xanh ngày mai.***
  > *Em xin chân thành cảm ơn Ban Giám khảo đã lắng nghe!"*

---

## 💡 PHỤ LỤC: BỘ CÂU HỎI PHẢN BIỆN BAN GIÁM KHẢO (Q&A CHEAT SHEET)

### Câu 1: "Tại sao nhóm chọn mô hình LightGBM cho dự báo nhu cầu của SMEs thay vì Deep Learning (LSTM / Transformer)?"
- **Trả lời:** Với đặc thù dữ liệu của doanh nghiệp SMEs (chuỗi thời gian từ vài chục đến vài trăm ngày cho mỗi SKU, dạng dữ liệu bảng có tính mùa vụ theo thứ trong tuần), **LightGBM Regressor** kết hợp các đặc trưng trễ tự hồi quy (`lag_1`, `lag_7`, `rolling_7`, `is_weekend`) cho độ chính xác vượt trội (**MAPE ~ 3,1%**), thời gian huấn luyện lại khi người dùng upload file CSV mới chỉ mất **dưới 0,2 giây** ngay trên CPU mà không đòi hỏi hạ tầng GPU đắt đỏ như LSTM/Transformer.

### Câu 2: "Cơ chế Auto Ensemble trong tối ưu lộ trình VRP của nhóm hoạt động cụ thể như thế nào?"
- **Trả lời:** Bài toán của nhóm là **Green CVRPTW** (có ràng buộc tải trọng, khung giờ nhận hàng của khách và né khung giờ cấm tải nội đô `16:00 – 18:00`). Khi bấm chạy **Auto Ensemble**, hệ thống tính ma trận khoảng cách đường bộ thực tế qua **OSRM** rồi chạy song song 3 thuật toán:
  1. **Clarke-Wright Savings + 2-Opt/Or-Opt** (tối ưu gộp chuyến theo độ tiết kiệm $S(i,j) = d(0,i) + d(0,j) - d(i,j)$).
  2. **Time-Window Nearest Neighbor + 2-Opt + Or-Opt** (ưu tiên độ khẩn cấp khung giờ).
  3. **Simulated Annealing (SA-GVRPTW)** (dùng 3 phép biến đổi Swap, Relocate, 2-Opt Reverse với xác suất Boltzmann $\exp(-\Delta E / T)$ để thoát cực tiểu địa phương).
  Sau đó hệ thống chấm điểm hàm mục tiêu tổng hợp (Quãng đường + Phát thải $\text{CO}_2$ theo tải trọng động + Phạt trễ giờ/cấm tải) và chọn ra phương án tối ưu nhất so với Baseline FIFO.

### Câu 3: "Điểm AI Match trên Sàn Ghép chuyến B2B được tính bằng công thức nào?"
- **Trả lời:** Hệ thống kiểm tra điều kiện tải trọng khả dụng ($0 < W_{\text{cargo}} \le W_{\text{avail}}$), tính quãng đường phải đi vòng thêm ($\Delta d_{\text{detour}}$), rồi chấm điểm theo 3 trọng số kinh tế vận tải:
  - **55%** Độ trùng hành lang tuyến đường: $\max(0, 1 - \Delta d_{\text{detour}} / d_{\text{standalone}})$
  - **30%** Hiệu suất lấp đầy tải trọng trống: $W_{\text{cargo}} / W_{\text{avail}}$
  - **15%** Độ giao thoa khung giờ xuất phát và nhận hàng.

### Câu 4: "Làm sao đảm bảo AI không tự ý tạo đơn nhập hàng hay thay đổi lộ trình sai lệch trong thực tế?"
- **Trả lời:** Nhóm thiết kế cơ chế **Human-in-the-Loop Action Proposal** kết hợp **RBAC 4 vai trò**. Khi 6 Agent trên đồ thị LangGraph phân tích xong, AI chỉ tạo ra **Bản đề xuất hành động (Proposal)** ở trạng thái `PENDING`. Chỉ những tài khoản có quyền **Manager** hoặc **Admin** mới có nút **`Duyệt & Áp dụng`** (hoặc `Từ chối`), và mọi thao tác duyệt đều được lưu vết bất biến vào bảng `activity_logs`.

---

## 🔥 BỔ SUNG: CÁC TÍNH NĂNG QUAN TRỌNG CẦN DEMO (PHẦN MỞ RỘNG)

> **⚠️ CHÚ Ý:** Các tính năng dưới đây đã được phát triển hoàn chỉnh trong hệ thống nhưng chưa được đề cập trong kịch bản 8 phút chính. Nên demo trong phần **Q&A mở rộng** hoặc **Video bổ sung**.

---

### 🔹 TÍNH NĂNG 1: QUẢN LÝ KHÁCH HÀNG & PHÂN TÍCH RFM (`02:00 phút`)

**Dữ liệu có sẵn:** 13 customers với tier VIP/Standard, total_spent tracking

**Demo Script:**
```
1. Vào menu "Quản lý Khách hàng"
2. Show danh sách 13 customers với thông tin:
   - Tên: Siêu Thị CoopMart Q1, Điện Máy Xanh Q3...
   - Tier: VIP (⭐) / Standard (👤)
   - Total Spent: 125M VNĐ, 95M VNĐ...
   - Địa chỉ: Quận 1, Quận 3, Quận 5...
   - Số orders: 12, 8, 5...

3. Click vào customer "Siêu Thị CoopMart Q1" (VIP):
   - Lịch sử 12 orders
   - Total revenue: 125M VNĐ
   - Average order value: 10.4M VNĐ
   - Last order: 2024-11-24

4. Highlight AI insights:
   - "Khách hàng VIP, đặt hàng đều đặn 2 tuần/lần"
   - "Sản phẩm ưa thích: SKU-001 (Nước Ngọt), SKU-005 (Sữa)"
   - "Đề xuất: Chương trình loyalty 5% discount"
```

**Lời thoại:**
> *"Hệ thống cũng quản lý toàn bộ 13 khách hàng với phân tier tự động. Khách hàng VIP như Siêu Thị CoopMart có lịch sử 12 đơn hàng với tổng giá trị 125 triệu đồng. AI phân tích thói quen mua hàng để đề xuất chương trình loyalty phù hợp."*

---

### 🔹 TÍNH NĂNG 2: QUẢN LÝ PHƯƠNG TIỆN & XE ĐIỆN (`01:30 phút`)

**Dữ liệu có sẵn:** 8 vehicles (4 Diesel, 2 Electric, 2 Hybrid)

**Demo Script:**
```
1. Vào menu "Quản lý Đội xe"
2. Show 8 vehicles với info cards:
   
   Diesel Vehicles:
   - 51C-892.45: Xe Tải 1.5T (Status: Available)
   - 60B-341.12: Xe Tải 2.5T (Status: Available)
   
   Electric Vehicles: ⚡
   - 50E-128.90: EV 1.2T (Status: Available)
   - [Xe điện thứ 2]
   
3. Click vào xe điện 50E-128.90:
   - Fuel type: Electric
   - Energy consumption: 28 kWh/100km
   - CO2: 14 kg/100km (giảm 54% vs Diesel)
   - Cost: 84,000 VNĐ/100km (giảm 69% vs Diesel)
   - Status: Available
   - Maintenance cost: -61% vs Diesel

4. Show comparison chart Diesel vs EV
```

**Lời thoại:**
> *"Đội xe gồm 8 phương tiện, trong đó có 2 xe điện. Xe EV tiêu thụ 28 kWh trên 100km, giảm 54% CO2 và tiết kiệm 69% chi phí so với xe Diesel. ROI payback chỉ 24 tháng."*

---

### 🔹 TÍNH NĂNG 3: NOTIFICATIONS & ALERTS REAL-TIME (`01:00 phút`)

**Dữ liệu có sẵn:** 23 notifications (warning, success, info)

**Demo Script:**
```
1. Click icon 🔔 Notifications trên header
2. Show 23 notifications với types:
   
   ⚠️ Warning (5):
   - "SKU-003 tồn kho thấp tại Kho Q7"
   - "Xe 51C-892.45 cần bảo dưỡng (18,500km)"
   - "5 đơn hàng chờ xử lý >2 ngày"
   
   ✅ Success (12):
   - "RT-2026-1102 tiết kiệm 24.5km và 7.48kg CO2"
   - "Dự báo SKU-001 đã cập nhật (accuracy 94.2%)"
   
   ℹ️ Info (6):
   - "Đơn hàng ORD-2026-029 đã giao thành công"
   - "AI đề xuất nhập 500 thùng SKU-003"

3. Filter theo type (Warning, Success, Info)
4. Mark as read functionality
```

**Lời thoại:**
> *"Hệ thống gửi 23 thông báo real-time bao gồm cảnh báo tồn kho thấp, xe cần bảo dưỡng, và thông báo tối ưu thành công. Người quản lý nắm bắt ngay những vấn đề cần xử lý."*

---

### 🔹 TÍNH NĂNG 4: INVENTORY TRANSACTIONS HISTORY (`01:30 phút`)

**Dữ liệu có sẵn:** 5 inventory transactions (IN, OUT, TRANSFER, ADJUST)

**Demo Script:**
```
1. Vào "Quản lý Kho" → Tab "Lịch sử Giao dịch"
2. Show 5 transactions với details:
   
   Transaction #1:
   - Type: IN (Nhập kho)
   - Product: SKU-003 (Mì Gói)
   - Quantity: +500 thùng
   - Warehouse: Kho Thủ Đức
   - Date: 2024-11-20
   - Reference: PO-20241120-001
   
   Transaction #2:
   - Type: OUT (Xuất kho)
   - Product: SKU-001 (Nước Ngọt)
   - Quantity: -150 thùng
   - Warehouse: Kho Q7
   - Date: 2024-11-22
   - Reference: ORD-2026-013
   
   Transaction #3:
   - Type: TRANSFER (Điều chuyển)
   - Product: SKU-005 (Sữa)
   - From: Kho Bình Dương
   - To: Kho Q7
   - Quantity: 200 thùng
   - Reason: "Cân bằng tồn kho"

3. Filter by type, date, warehouse
4. Export to Excel
```

**Lời thoại:**
> *"Mọi giao dịch nhập, xuất, điều chuyển đều được ghi nhận với reference code và lý do. Điều này đảm bảo minh bạch và truy xuất nguồn gốc hàng hóa."*

---

### 🔹 TÍNH NĂNG 5: EXPENSES TRACKING BY CATEGORY (`01:30 phút`)

**Dữ liệu có sẵn:** 28 expenses records (5 categories: fuel, labor, storage, maintenance, carbon_tax)

**Demo Script:**
```
1. Vào "Báo cáo & ESG" → Tab "Chi tiết Chi phí"
2. Show pie chart breakdown by category:
   
   Fuel: 15.5M VNĐ (48%)
   Labor: 8.2M VNĐ (25%)
   Storage: 4.1M VNĐ (13%)
   Maintenance: 2.8M VNĐ (9%)
   Carbon Tax: 1.6M VNĐ (5%)
   
   Total: 32.2M VNĐ/tháng

3. Show line chart trend 60 ngày:
   - Fuel cost tăng 5% (do giá xăng)
   - Maintenance giảm 12% (do xe điện)
   - Carbon tax giảm 32% (do tối ưu)

4. Drill down vào Fuel expenses:
   - 28 records trong 60 ngày
   - Average: 550K VNĐ/ngày
   - Peak day: 850K VNĐ (2024-11-15)
   - Note: "Chuyến xa Bình Dương - Đồng Nai"
```

**Lời thoại:**
> *"Hệ thống tracking chi phí theo 5 categories với 28 records. Chi phí nhiên liệu chiếm 48%, nhưng đã giảm 21% nhờ tối ưu tuyến đường. Carbon tax giảm 32% do sử dụng xe điện."*

---

### 🔹 TÍNH NĂNG 6: AI CONVERSATIONS HISTORY (`01:00 phút`)

**Dữ liệu có sẵn:** 2 conversations with 26 messages

**Demo Script:**
```
1. Vào "Trợ lý Multi-Agent AI" → Tab "Lịch sử Hội thoại"
2. Show 2 conversations:

   Conversation #1: "Dự báo nhu cầu và tối ưu tuyến"
   - 15 messages (8 user, 7 assistant)
   - Created: 2024-11-24
   - Topics: Forecast SKU-001, Route optimization, Cost analysis
   
   Conversation #2: "Phân tích ESG tháng 11"
   - 11 messages (5 user, 6 assistant)
   - Created: 2024-11-25
   - Topics: Carbon footprint, EV recommendation, ROI calculation

3. Click vào Conversation #1:
   - Show full chat history
   - Highlight agent names per message
   - Show reasoning traces
   - Export conversation to PDF

4. Resume conversation (stateful):
   - User: "Thế còn SKU-002 thì sao?"
   - AI: "Dựa trên context trước, tôi phân tích SKU-002..."
```

**Lời thoại:**
> *"Toàn bộ hội thoại với AI được lưu lại. Người quản lý có thể xem lại các phân tích trước đó và tiếp tục hỏi mà không cần repeat thông tin nhờ cơ chế stateful của LangGraph."*

---

### 🔹 TÍNH NĂNG 7: SUPPLIERS MANAGEMENT (`01:00 phút`)

**Dữ liệu có sẵn:** 4 suppliers với thông tin chi tiết

**Demo Script:**
```
1. Vào "Quản lý Đối tác" → Tab "Nhà Cung cấp"
2. Show 4 suppliers:

   Supplier #1: Nhà Máy Bao Bì Sài Gòn
   - Products: Thùng carton, Màng PE, Túi PE
   - Address: KCN Tân Bình Hiệp, Bình Dương
   - Phone: 028-312-3456
   - Email: saigon@packaging.vn
   - Debt: 0 VNĐ
   - Rating: 4.5/5 ⭐
   
   Supplier #2: Công Ty Pallet Việt
   - Products: Pallet gỗ, Pallet nhựa
   - Address: KCN VSIP 1, Bình Dương
   - Debt: 0 VNĐ
   - Rating: 4.8/5 ⭐

3. Click vào supplier #1:
   - Purchase order history (5 POs)
   - Total purchased: 45M VNĐ (6 tháng)
   - Payment terms: Net 30
   - Lead time: 3 ngày
   - Quality score: 95%
```

**Lời thoại:**
> *"Hệ thống quản lý 4 nhà cung cấp với lịch sử mua hàng, đánh giá chất lượng và tracking công nợ. Điều này giúp tối ưu nguồn hàng và đàm phán giá tốt hơn."*

---

### 🔹 TÍNH NĂNG 8: ACTIVITY LOGS (AUDIT TRAIL) (`01:00 phút`)

**Demo Script:**
```
1. Vào "Cài đặt" → Tab "Nhật ký Hoạt động"
2. Show activity logs với filters:
   
   Recent activities (20 records):
   - [2024-11-25 14:30] Admin "Nguyễn Văn A" created order ORD-DEMO-001
   - [2024-11-25 14:35] Manager "Trần Thị B" approved route RT-2026-1105
   - [2024-11-25 15:20] System "AI Agent" generated forecast for SKU-001
   - [2024-11-25 15:45] Dispatcher "Lê Văn C" updated vehicle status to "In Transit"
   - [2024-11-25 16:00] Admin "Nguyễn Văn A" exported ESG report to PDF

3. Filter by:
   - User: Admin, Manager, System
   - Action: Create, Update, Delete, Approve, Export
   - Entity: Order, Route, Forecast, Report
   - Date range: Last 7 days

4. Export audit trail to Excel for compliance
```

**Lời thoại:**
> *"Mọi hành động quan trọng đều được ghi log với timestamp, user, và chi tiết thay đổi. Điều này đảm bảo tuân thủ ISO và truy xuất nguồn gốc quyết định."*

---

## 📊 BẢNG TỔNG HỢP TÍNH NĂNG ĐÃ DEMO VS CHƯA DEMO

| # | Tính năng | Đã demo (8 phút) | Cần bổ sung | Thời gian | Data ready |
|---|-----------|------------------|-------------|-----------|------------|
| 1 | Dashboard KPIs | ✅ Đã demo | - | - | ✅ |
| 2 | Orders Management | ✅ Đã demo | - | - | ✅ |
| 3 | Inventory Management | ✅ Đã demo | - | - | ✅ |
| 4 | Demand Forecasting | ✅ Đã demo | - | - | ✅ |
| 5 | Route Optimization | ✅ Đã demo | - | - | ✅ |
| 6 | ESG Dashboard | ✅ Đã demo | - | - | ✅ |
| 7 | Multi-Agent AI Chat | ✅ Đã demo | - | - | ✅ |
| 8 | Live-code 15 phút | ✅ Đã demo | - | - | ✅ |
| 9 | Coloading B2B | ✅ Đã demo | - | - | ✅ |
| 10 | **Customers Management** | ❌ Chưa demo | ✅ Cần bổ sung | 2 phút | ✅ 13 customers |
| 11 | **Vehicles Management** | ❌ Chưa demo | ✅ Cần bổ sung | 1.5 phút | ✅ 8 vehicles |
| 12 | **Notifications** | ❌ Chưa demo | ✅ Cần bổ sung | 1 phút | ✅ 23 notifications |
| 13 | **Inventory Transactions** | ❌ Chưa demo | ✅ Cần bổ sung | 1.5 phút | ✅ 5 transactions |
| 14 | **Expenses Tracking** | ❌ Chưa demo | ✅ Cần bổ sung | 1.5 phút | ✅ 28 expenses |
| 15 | **AI Conversations History** | ❌ Chưa demo | ✅ Cần bổ sung | 1 phút | ✅ 2 conversations |
| 16 | **Suppliers Management** | ❌ Chưa demo | ✅ Cần bổ sung | 1 phút | ✅ 4 suppliers |
| 17 | **Activity Logs (Audit)** | ❌ Chưa demo | ✅ Cần bổ sung | 1 phút | ✅ Ready |

**Tổng thời gian bổ sung:** ~10 phút (cho video demo mở rộng hoặc Q&A)

---

## 🎬 ĐỀ XUẤT CẤU TRÚC VIDEO DEMO

### **Video 1: Demo Chính (8 phút)** - Đã có script đầy đủ
- Phần I-VI như hiện tại

### **Video 2: Demo Mở Rộng (10 phút)** - CẦN TẠO SCRIPT MỚI
- 00:00-02:00: Customers & Suppliers Management
- 02:00-03:30: Vehicles Management (Diesel vs EV)
- 03:30-05:00: Expenses Tracking & Analysis
- 05:00-06:30: Notifications & Alerts
- 06:30-08:00: Inventory Transactions History
- 08:00-09:00: AI Conversations History
- 09:00-10:00: Activity Logs & Audit Trail

### **Video 3: Q&A Deep Dive (5 phút)** - Mở rộng từ 4 câu hiện tại
- Thêm 6 câu hỏi nữa (tổng 10 câu)

---

## 🆘 CÂU HỎI BỔ SUNG CHO BAN GIÁM KHẢO

### Câu 5: "Làm sao phân biệt khách hàng VIP và Standard? Có tự động không?"
- **Trả lời:** Hệ thống tự động phân tier dựa trên 3 chỉ số RFM:
  - **Recency:** Đặt hàng trong 30 ngày gần nhất
  - **Frequency:** Số lượng orders (>10 orders → VIP)
  - **Monetary:** Tổng giá trị (>50M VNĐ → VIP)
  Khách hàng như Siêu Thị CoopMart có 12 orders với 125M VNĐ được tự động gắn tier VIP và nhận ưu đãi 5-10%.

### Câu 6: "Xe điện có phù hợp với tất cả tuyến đường không?"
- **Trả lời:** Hệ thống phân tích 3 yếu tố:
  1. **Quãng đường:** EV phù hợp với tuyến <150km (1 lần sạc)
  2. **Hạ tầng sạc:** Kiểm tra có trạm sạc trên route không
  3. **Thời gian giao:** Tuyến cần giao gấp <4h không phù hợp vì phải dừng sạc 20-30 phút
  Với tuyến RT-2026-1102 (68.5km, 4.2h), EV hoàn toàn phù hợp và tiết kiệm 64% chi phí.

### Câu 7: "Notifications có spam không? Làm sao lọc?"
- **Trả lời:** Hệ thống có 3 mức độ ưu tiên:
  - 🔴 **Critical:** Hết hàng, xe hỏng, đơn trễ >1 ngày
  - ⚠️ **Warning:** Tồn kho thấp, xe cần bảo dưỡng
  - ℹ️ **Info:** Dự báo đã cập nhật, route đã tối ưu
  User có thể tắt notification Info, chỉ nhận Critical và Warning. Có thể filter theo type và mark as read.

### Câu 8: "Expenses tracking có connect với kế toán không?"
- **Trả lời:** Hiện tại hệ thống tracking riêng, nhưng có export Excel theo format chuẩn kế toán VN:
  - Sheet 1: Tổng hợp theo category
  - Sheet 2: Chi tiết từng expense với reference code
  - Sheet 3: So sánh tháng trước
  Có thể integrate với phần mềm kế toán qua API hoặc import Excel.

### Câu 9: "AI Conversations có giới hạn số lượng không?"
- **Trả lời:** Không giới hạn. Mỗi conversation được lưu với checkpoint trong database TiDB Cloud. User có thể:
  - Tạo conversation mới cho topic khác
  - Resume conversation cũ (stateful)
  - Export to PDF để archive
  - Search trong history theo keyword
  Hiện có 2 conversations với 26 messages demo sẵn.

### Câu 10: "Activity Logs có thể bị xóa/sửa không?"
- **Trả lời:** KHÔNG. Activity logs là **immutable** (bất biến):
  - Chỉ có quyền INSERT, không có UPDATE/DELETE
  - Mỗi log có hash signature để verify integrity
  - Chỉ Super Admin mới xem được full logs
  - Export để compliance audit (ISO 27001, SOC 2)
  Điều này đảm bảo truy xuất nguồn gốc 100%.

---

## ✅ CHECKLIST BỔ SUNG SCRIPT

- [ ] Viết script chi tiết 8 tính năng mới (10 phút)
- [ ] Thêm 6 câu hỏi Q&A (đã có ở trên)
- [ ] Chuẩn bị screenshots cho 8 tính năng
- [ ] Tạo bảng so sánh tính năng vs đối thủ
- [ ] Practice demo mở rộng 10 phút
- [ ] Export data samples cho từng tính năng

---

**📝 Kết luận:** Kịch bản 8 phút hiện tại đã cover các tính năng CỐT LÕI (80% giá trị), nhưng còn **8 tính năng quan trọng chưa demo** chiếm 20% còn lại. Đề xuất tạo thêm **Video Demo Mở Rộng 10 phút** để BGK thấy hệ thống hoàn chỉnh hơn.
