# Phiếu nghiên cứu
Paper: Aldyaflah, Zhao, Upadhyay, Lagos (2023), Applied Sciences 13, 5282, DOI 10.3390/app13095282. CC BY 4.0. Ba câu hỏi gốc: mức độ giống CSDL truyền thống; cấu trúc linh hoạt và tiết kiệm gas; có nên đưa xử lý phức tạp vào contract. Algorithm 1 phân quyền; Algorithm 2 mảng và mapping tag; Figure 8–9 tích hợp IPFS; Table 1 bốn mẫu genome; Figure 11 kích thước; Figure 13–15 độ trễ/gas. Data Availability Statement: Not applicable. Không tuyên bố có dataset toàn bộ từ paper.

RQ1: RBAC có chặn ghi trái phép không? H1: V1 chặn toàn bộ tình huống thử được xác định. RQ2: CID có giảm gas khi payload lớn? H2: gas V1-IPFS ít phụ thuộc kích thước. RQ3: mã hóa và thu hồi khóa làm giảm lộ nội dung không? H3: V2 không ghi plaintext lên chain và không giải mã qua vault sau revoke. Tiêu chí định trước: round-trip đúng, ghi trái phép không đổi trạng thái, dữ liệu đã sửa bị AES-GCM từ chối. Đối tượng: tài khoản giả lập và payload ASCII.

## Ánh xạ
| Paper | Dự án | Khác biệt |
|---|---|---|
| Algorithm 1 | setRole, allowed | enum thứ bậc; chỉ owner cấp/xóa admin; khác paper |
| Algorithm 2 | write/read/readRecent | giới hạn đầu vào, không readAll riêng |
| Table 1 | paper_comparison.csv | bốn mẫu, compiler/EVM khác; không tái lập bốn đối thủ |
| Figure 11 | raw.csv | 11 kích thước thay vì toàn bộ 640 |
| Figure 13–15 | raw.csv | local offline, latency khác định nghĩa |
| Phần mở rộng | V2 | AES-GCM, vault, negative tests |

## Threat model
Trust boundary: người dùng → ứng dụng → chain/IPFS. Đối tượng đe dọa: guest/reader không có quyền ghi; người quan sát dữ liệu chain/IPFS; dữ liệu bị thay đổi. Owner và tiến trình giữ khóa được tin cậy. Không nghiên cứu xâm nhập máy chủ, khóa đã bị sao chép, DoS phân tán hoặc public chain. STRIDE: spoofing (khóa ví), tampering (RBAC/AEAD), repudiation (receipt), disclosure (mã hóa), DoS (giới hạn input nhưng query còn có thể lớn), elevation (role management). Không khẳng định giải quyết đầy đủ STRIDE.

## Hạn chế / phân tích
1. Paper giả định xác thực mạnh; nguyên mẫu chỉ kiểm thử vai trò local. 2. Quyền đọc contract không bảo đảm bí mật blockchain; V2 mã hóa off-chain. 3. Gas phụ thuộc compiler và EVM; cố định cấu hình và báo cáo khác biệt. 4. Query tag đơn giản, không mô phỏng toàn bộ CSDL. 5. IPFS không bảo đảm xóa toàn cầu; đo thu hồi khóa quản lý, không đánh đồng với xóa. 6. Vault bộ nhớ không có phân phối khóa hay xác thực ứng dụng hoàn chỉnh. 7. Ba lần chạy chỉ mô tả ổn định; không tuyên bố ý nghĩa thống kê. 8. SmartBugs chỉ làm nguồn tham khảo, chưa tái lập các contract gốc.

## Chỉ số và báo cáo
EPR = blocked/attempts; coverage từ solidity-coverage; gas overhead = (new-base)/base; data minimization = 1 - plaintext bytes new/base (chỉ tính payload, metadata vẫn công khai); revocation = managed denied/attempts; latency mean/SD. So sánh theo cùng seed, tag_mode, size; phân tích điểm 31/32/33 byte, lần ghi đầu, chênh lệch timing. Ablation: V1-IPFS vs V2 (mã hóa/khóa); V0 vs V1 (RBAC). Ghi cả lỗi, tài nguyên, thời gian tổng. Không báo cáo 100% xóa dữ liệu. Legal mapping đề xuất: GDPR 5 (minimization), 17 (erasure giới hạn), 25 (privacy by design), 32 (security); không phải chứng nhận tuân thủ. DOI 10.1093/cybsec/tyaf002 cần giữ nếu giảng viên bắt buộc; kiểm tra Q1 theo năm/ngành.
