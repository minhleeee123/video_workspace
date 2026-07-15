# BẢN TÓM TẮT ĐẦY ĐỦ: WORKSHOP 3 - BIẾN Ý TƯỞNG AI THÀNH MỘT MVP
**Diễn giả:** **Anh Việt Phạm** (AI Engineer tại Dopeed AI, Cựu Research Engineer tại Singapore Management University - SMU, Thành viên ban kỹ thuật AI for Vietnam Foundation)  
**Host:** Việc Trúc  
**Đơn vị tổ chức:** FPT AI Factory & AI for Vietnam (AIVN)  
**Sự kiện:** Vietnam AI Innovation Challenge

---

## I. GIỚI THIỆU & MỤC TIÊU WORKSHOP
Buổi Workshop 3 với chủ đề **"Biến ý tưởng AI thành một MVP"** tập trung trực tiếp vào tiêu chí đầu tiên của thang điểm D-Day:
*   **Technical Implementation & Engineering Depth (20 điểm):** Xây dựng nguyên mẫu chạy được (Minimum Viable Product - MVP), tối ưu cấu trúc code và đảm bảo chất lượng kỹ thuật, tính thực tiễn và chiều sâu kỹ thuật của giải pháp.

Diễn giả Việt Phạm đã hướng dẫn các đội thi cách cài đặt, cấu hình môi trường và các nguyên tắc tư duy lập trình cốt lõi khi phát triển phần mềm có sự hỗ trợ của các AI Agent (như Claude Code hoặc Cursor).

---

## II. CÀI ĐẶT CÔNG CỤ & MÔI TRƯỜNG PHÁT TRIỂN (Setup Guide)
Để chuẩn bị cho buổi lập trình thực tế (Build-along), các đội thi cần thiết lập các công cụ cốt lõi sau:

1.  **Trình soạn thảo mã nguồn tích hợp AI:**
    *   **Claude Code:** Công cụ dòng lệnh (CLI) của Anthropic có khả năng trực tiếp đọc/ghi file và thực thi lệnh kiểm thử trên máy.
    *   **Cursor / VS Code (Extension Claude Code):** Trình soạn thảo chuyên dụng hỗ trợ lập trình bằng AI tốt nhất hiện nay (khuyên dùng các phiên bản Pro để tránh giới hạn lượt chat).
2.  **Đóng gói môi trường bằng Docker:**
    *   Giúp ảo hóa môi trường chạy của ứng dụng, tránh các lỗi kinh điển "code chạy được trên máy em nhưng lỗi trên máy khác" do xung đột hệ điều hành (macOS, Windows, Linux).
3.  **Groq API Key:**
    *   Groq cung cấp các mô hình mã nguồn mở hàng đầu (Llama 3.1 8B/70B, Whisper) với tốc độ phản hồi cực nhanh. 
    *   Phiên bản miễn phí (Free Tier) cung cấp giới hạn khá lớn (~14.000 requests/ngày, 6.000 tokens/phút), rất phù hợp cho việc xây dựng prototype.

---

## III. QUẢN LÝ QUY TẮC PHÁT TRIỂN VỚI FILE `agent.md`
Khi lập trình với AI Agent, việc đưa ra các nguyên tắc ngay từ đầu để định hướng AI là cực kỳ quan trọng. File `agent.md` (hoặc `.clippy.md`) đặt tại thư mục gốc của dự án chứa các quy tắc mà AI bắt buộc phải đọc trước khi code:

*   **Quy tắc viết code:** Yêu cầu AI viết các hàm ngắn gọn (dưới 50 dòng nếu có thể) để dễ kiểm soát và bảo trì.
*   **Bảo mật thông tin:** Tuyệt đối cấm AI đọc vào các file cấu hình nhạy cảm chứa API Key như `.env` để tránh rò rỉ khóa bí mật.
*   **Luồng kiểm soát chất lượng (Verification):** 
    *   AI phải xây dựng kế hoạch (Plan) chi tiết ➡️ Lập trình (Code) ➡️ Chạy kiểm thử tự động (Auto testing/Linter) ➡️ Yêu cầu người dùng duyệt (Human Approval) trước khi ghi đè hoặc chuyển sang tính năng mới.
*   **Quản lý bộ nhớ ngữ cảnh (Context length):** Khi cửa sổ ngữ cảnh đầy khoảng 40%, hãy dùng lệnh `compact` để nén các thông tin cũ hoặc dùng lệnh `clear` để bắt đầu một task mới nhằm tiết kiệm token và tăng độ chính xác của AI.

---

## IV. NGUYÊN TẮC LẬP TRÌNH VỚI AI AGENT (Agentic Coding Cheat Sheet - QCCP)
Để làm việc hiệu quả với AI, kỹ sư cần trang bị 10 nguyên tắc tư duy lập trình sau:

1.  **Mô tả yêu cầu thay vì cách làm:** Tập trung nói rõ kết quả mong muốn (What) thay vì hướng dẫn từng dòng code chạy như thế nào (How).
2.  **Tạo vòng lặp phản hồi (Feedback loop):** Chụp ảnh màn hình giao diện bị lỗi và tải trực tiếp vào AI để nó phân tích giao diện UI và sửa lỗi logic thay thế.
3.  **Tách biệt Pha lập hoạch & Thực thi:** Yêu cầu AI đưa ra bản kế hoạch (Plan) trước khi cho phép nó viết code hàng loạt.
4.  **Một Prompt - Một nhiệm vụ (One Task per Prompt):** Chia nhỏ các tính năng và yêu cầu AI giải quyết từng bước một, tránh nhồi nhét quá nhiều việc vào một câu lệnh.
5.  **Cung cấp ngữ cảnh lỗi cụ thể:** Đưa log lỗi cụ thể, đầu vào thực tế và kết quả mong muốn để AI khoanh vùng sửa lỗi chính xác.
6.  **Yêu cầu bằng chứng chạy thử (Proofs):** AI phải chỉ ra đã chạy bao nhiêu test case và kết quả pass là bao nhiêu trước khi bàn giao code.
7.  **Đặt ràng buộc rõ ràng:** Yêu cầu code đơn giản nhất có thể để tránh hiện tượng AI tự động viết thêm các file rườm rà (Over-engineering).
8.  **Sử dụng Rewind (Rewriting):** Khi AI sửa lỗi đè lên lỗi khiến dự án rối tung, hãy quay lại (rewind/reset) thời điểm code hoạt động ổn định nhất và prompt lại từ đầu.
9.  **Quản lý ngữ cảnh (Context management):** Dọn dẹp các chat log cũ khi chuyển đổi tính năng.
10. **Cung cấp code mẫu (Few-shot prompting):** Đưa code mẫu có sẵn để AI tham khảo và học hỏi cấu trúc.

---

## V. THỰC HÀNH XÂY DỰNG ỨNG DỤNG GIÁO DỤC (Build-along Application)
Buổi workshop tiến hành xây dựng thực tế một ứng dụng Flashcard học tiếng Anh cá nhân hóa cho người Việt:
*   **Ý tưởng xuất phát từ nỗi đau thực tế (Pain point):** Người Việt học tiếng Anh thường gặp khó khăn lớn về phát âm (như thiếu âm cuối - ending sounds).
*   **Giải pháp:** Tích hợp API chuyển đổi văn bản thành giọng nói (Google Text-to-Speech) và API Whisper để nhận diện giọng nói người học rồi so sánh với phát âm chuẩn (từ các từ điển Cambridge/Oxford) để chấm điểm và phát hiện lỗi sai.
*   **Quy trình phát triển:**
    1.  Xây dựng tính năng đăng nhập/xác thực người dùng (Authentication).
    2.  Tạo tính năng thẻ ghi nhớ (Flashcard).
    3.  Lưu trữ và giám sát tiến độ học tập (Progress tracking).
    4.  Cải thiện giao diện UI/UX thông qua phản hồi thiết kế của chuyên gia.

---

## VI. GIẢI ĐÁP THẮC MẮC & CHIA SẺ THỰC TẾ CỦA HỌC VIÊN

### 1. Giải pháp tiết kiệm Token khi dùng AI
*   **Prompt bằng tiếng Anh:** Vì bộ mã hóa của mô hình AI (Tokenizer) hoạt động tối ưu nhất trên tiếng Anh. Prompt bằng tiếng Việt tốn số lượng token gấp nhiều lần, dễ gây hết hạn mức sử dụng (limit).
*   **Sử dụng plugin hỗ trợ:** Tham khảo các thư viện nén prompt như **Caveman** trên GitHub để rút gọn các chỉ thị lập trình mà không giảm chất lượng kết quả.

### 2. Lời khuyên dành cho người không biết code (Non-tech)
*   **Đừng ngần ngại vì thiếu kỹ thuật:** Cả Claude Code và Cursor đều hỗ trợ đắc lực cho người không biết code. Hãy bắt đầu bằng cách mô tả ý tưởng tổng quan bằng sơ đồ (diagram), yêu cầu AI thiết kế thư mục và hướng dẫn bạn từng bước chạy ứng dụng trên trình duyệt.
*   **Tập trung vào viết prompt chuẩn:** Sự kiên nhẫn, khả năng mô tả logic rõ ràng và tinh thần tự học là chìa khóa quan trọng nhất.

### 3. Các case study xuất sắc từ học viên trong buổi học
*   **App luyện phát âm của anh Hoàng (Hưng Yên):** Triển khai trực tiếp và deploy lên trình duyệt web cho mọi người cùng chạy thử. Diễn giả gợi ý cải tiến phát âm bằng việc tích hợp API Google Text-to-Speech.
*   **Hệ thống đánh giá năng lực 4 kỹ năng của cô Yến (Giáo viên):** Xây dựng trên Google Apps Script, tích hợp AI để tự động chấm điểm, xuất giấy khen tự động cho học sinh đạt 85%+ và tích hợp bảo mật mật khẩu cho giáo viên.
