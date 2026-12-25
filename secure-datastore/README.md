# Secure Datastore Lab 1.0

Kho dữ liệu Ethereum Smart Contract và IPFS. Thử nghiệm trên Hardhat local, dữ liệu giả lập.

## Cài đặt

Cài Node.js 22, Python 3 và IPFS Kubo từ https://docs.ipfs.tech/install/command-line/. Mở terminal tại thư mục dự án.

```powershell
npm ci
npm test
npm run coverage
```

Hardhat sử dụng mạng nội bộ ID 31337. Không cần MetaMask hoặc ETH thật.

## Chạy IPFS và thực nghiệm

Mở PowerShell thứ nhất:

```powershell
$env:IPFS_PATH = "$PWD/ipfs-lab"
ipfs init
ipfs daemon --offline
```

Nếu repo lab đã được khởi tạo thì bỏ qua ipfs init. Chỉ sử dụng API localhost 127.0.0.1:5001. Không sử dụng repo IPFS có dữ liệu thật.

Mở PowerShell thứ hai tại thư mục dự án:

```powershell
npm run prepare:data
npm run demo
npm run experiment
npm run summary
npm run verify
```

## Dữ liệu

Genome (4 mẫu): bài báo DOI 10.3390/app13095282, mục 5.1, CC BY 4.0.
Synthetic: 33 payload ASCII, seed 11, 22, 33.
SmartBugs Curated: 143 tệp / 10 nhóm. Giữ manifest, thống kê và giấy phép repository; không phân phối lại các hợp đồng gốc khi chưa kiểm tra giấy phép từng tệp.

```powershell
git clone https://github.com/smartbugs/smartbugs-curated.git data/smartbugs
git -C data/smartbugs checkout 230e649123477eff332742a59a1c7cc6dc286cab
python scripts/smartbugs.py data/smartbugs
```

Lệnh này chỉ kiểm kê tệp, không thực thi hợp đồng. Manifest gốc nằm trong results/original.

## Kiểm tra xóa cục bộ

Dừng daemon IPFS lab cũ. Dùng repo mới hoàn toàn chứa dữ liệu thử nghiệm, không chứa dữ liệu cần giữ.

PowerShell thứ nhất:

```powershell
$env:IPFS_PATH = "$PWD/ipfs-delete-lab"
ipfs init
ipfs daemon --offline
```

PowerShell thứ hai:

```powershell
$env:IPFS_PATH = "$PWD/ipfs-delete-lab"
$env:DEDICATED_IPFS_LAB = "YES"
npm run delete:local
```

Kết quả lưu results/ipfs_delete_test.json. Không chứng minh xóa toàn cầu.

## Kết quả

- results/original: dữ liệu sử dụng trong báo cáo 43 trang (Node 25.9.0, có cảnh báo Hardhat).
- results/node22: dữ liệu chạy lại trên Node 22.23.5 có trong gói RAR.
- figures/report: 7 biểu đồ đúng với báo cáo.
- figures: biểu đồ đen trắng tính lại từ results/original.
- docs/RESEARCH.md: câu hỏi, giả thuyết, phương pháp và giới hạn.
- package-lock.json: khóa phụ thuộc từ gói RAR.

Kết quả mới chỉ ghi trong results/. Hai bộ kết quả lịch sử không bị ghi đè. Node 22 có số đo latency khác. Không tuyên bố an toàn tuyệt đối hoặc tuân thủ pháp lý.

## Tài liệu tham khảo

1. https://doi.org/10.3390/app13095282
2. https://doi.org/10.1093/cybsec/tyaf002
3. https://github.com/smartbugs/smartbugs-curated

Tạo lại biểu đồ đen trắng (không bắt buộc để chạy smart contract):

```powershell
python -m pip install -r requirements-figures.txt
python scripts/figures.py
```
