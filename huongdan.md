Giải pháp chạy qua Docker trên Windows:

Yêu cầu: Docker Desktop đang chạy

Bước 1: Tải file Linux binary observathon-practice-linux-x64.zip từ release → unzip → đặt file observathon-sim vào bin/practice/

Bước 2: Chạy lệnh này trong PowerShell:

docker run --rm
-v "D:\AI_Vin\lab13\Day-13-Lab-Observathon:/lab"
python:3.12-slim `
bash -c "cd /lab && chmod +x bin/practice/observathon-sim && ./bin/practice/observathon-sim --config solution/config.json --wrapper solution/wrapper.py --out run_output.json"
Giải thích:

--rm — xóa container sau khi chạy xong
-v "...:/lab" — mount thư mục lab vào trong container
python:3.12-slim — image Linux có sẵn Python (binary cần Python runtime)
chmod +x — cấp quyền chạy cho file Linux binary
Kết quả: File run_output.json sẽ xuất hiện trong thư mục lab như bình thường.
