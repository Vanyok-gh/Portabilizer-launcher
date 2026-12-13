# Có gì mới trong Portabilizer

## v11.9

- Các chuỗi mới của chương trình đã được dịch sang mọi ngôn ngữ giao diện
- Cửa sổ Qt: nhãn, nút và hộp thoại trước đây vẫn bằng tiếng Nga nay đã được dịch

## v11.8

- Cửa sổ Qt: Chế độ R (triệt để) giờ hoạt động ngay trong cửa sổ mới, không cần mở cửa sổ cũ. Phiên bản được chuyển ở thẻ "Phiên bản", cửa sổ chuyển sang màu đỏ, và chương trình hỏi xác nhận trước khi xóa nguồn. Nhiều thư mục hoặc đĩa được nhập vào ô "Tệp hoặc thư mục", phân tách bằng " | " (trong Chế độ R, nút "Thư mục..." thêm thư mục vào danh sách). Lối tắt "Portabilizer (R)" mở cửa sổ Qt thẳng vào Chế độ R
- Cửa sổ Qt: nền "Sóng" (sóng mềm như trình bảo vệ màn hình của máy chơi game, không có đầu và cuối; là mặc định, có thể chuyển sang các đốm màu). Nút "Chế độ đầy đủ" được chuyển từ góc cửa sổ sang thẻ "Giao diện" và giờ mang tên "Phiên bản cũ"
- Cửa sổ Qt: nền động. Nút "Thêm ảnh động" (GIF, WebP, APNG); tùy chọn cho đoạn cuối của clip mờ dần êm vào đoạn đầu để không thấy chỗ nối. Clip được nạp vào bộ nhớ với giới hạn khoảng 256 MB
- Lối tắt: sau khi tạo, biểu tượng trên màn hình nền được làm mới, và nếu không tạo được, lý do được ghi vào nhật ký
- Trò chơi X-Ray từ GOG: ngôn ngữ trò chơi (lồng tiếng và văn bản) được chuyển từ `languages` vào `localization`, giống như trình cài đặt làm. Nếu không, trò chơi bị sập ở đoạn giới thiệu với màn hình đen
- Khi kết thúc công việc, nhật ký cho biết mỗi giai đoạn mất bao lâu
- Quét virus nhanh hơn: bản thân tệp nén không được quét (nội dung giải nén từ nó được quét trước khi chạy bất cứ thứ gì trong đó), và `Extracted_archive` đã quét rồi không bị quét lại ở cuối
- Trò chơi X-Ray từ trình cài đặt GOG: trò chơi đóng ngay sau khi khởi chạy vì `fsgame.ltx` không có đường dẫn lưu game và nhật ký (trình cài đặt mới thêm chúng). Portabilizer giờ tự thêm vào, tệp trước đó được giữ lại dưới tên `fsgame.ltx.orig`. Với thư mục đã tạo, hãy chạy chế độ "Chỉ Launch.bat"
- Kết nối phần mềm diệt virus bên ngoài (MalwareTrace và các phần mềm khác) qua giao thức 1-10, được mô tả trong `docs/ANTIVIRUS_PROTOCOL.md`: Portabilizer gửi tệp cho nó (`--check <path> --json`), tiếp tục khi "sạch", tạm dừng khi "đáng ngờ" (mở phần mềm diệt virus / tiếp tục và tự chịu rủi ro / dừng), và dừng khi có mối đe dọa. Nếu không có phần mềm diệt virus hoặc nó không phản hồi theo giao thức, việc quét bằng Microsoft Defender hoạt động như trước

## v11.7

- Tệp nén phát hành giờ có thư mục `source` chứa mã nguồn: nếu máy tính chặn `Portabilizer.exe`, thì `Portabilizer.bat` tự chạy chương trình qua Python (trước đây nó báo thiếu `portabilizer_v8.py`)
- Cửa sổ Qt: sau khi đổi ngôn ngữ, chương trình khởi động lại bằng Qt (trước đây mở cửa sổ cũ); danh sách ngôn ngữ đọc được với mọi chủ đề
- Ô chọn mới "X-Ray: thay fsgame.ltx bằng tệp chuẩn" (ở cả hai cửa sổ, tùy chọn `--force-fsgame`): phương án dự phòng nếu trò chơi không khởi động được do các đường dẫn trong fsgame.ltx, vốn khác nhau giữa các bản phát hành. Tệp trước đó được lưu thành fsgame.ltx.orig, thư mục dữ liệu được tạo trong App\\_appdata_
- Cửa sổ Qt: thêm các thẻ "Chẩn đoán", "Phiên bản" (kiểm tra cập nhật), "Ảnh ISO" và "Ngôn ngữ". Ngôn ngữ giờ cũng được áp dụng trong cửa sổ mới. Chế độ R và "Nhiều đĩa" được mở bằng nút "Chế độ đầy đủ"
- Trò chơi X-Ray: nếu thư mục dữ liệu trong `fsgame.ltx` (`$app_data_root$`: tệp lưu, nhật ký, cài đặt) không tồn tại, Portabilizer sẽ tạo nó. Thiếu thư mục này, trò chơi đóng ngay sau khi khởi động với lỗi `assertion failed: path_exist($app_data_root$)`. Với thư mục đã tạo, hãy chạy chế độ "Chỉ Launch.bat"
- Cửa sổ Qt: có cùng các cài đặt như cửa sổ đầy đủ. "Giao diện": chủ đề (gồm chủ đề của riêng bạn và các chủ đề đỏ cho R), "Màu riêng", kích thước giao diện, độ trong suốt cửa sổ, phối màu theo ảnh. "Trình chuyển đổi": chế độ khởi chạy (UAC) và các ô chọn (TGA sang PNG, tắt tối ưu hóa toàn màn hình, xóa phần thừa, nén NTFS). Các chú thích mới hiện chỉ có bằng tiếng Nga
- Portabilizer.exe giờ mở cửa sổ Qt mới (PySide6 được tích hợp trong exe). Nút "Chế độ đầy đủ" mở cửa sổ cũ với tất cả các thẻ, tại đó "Giao diện" -> "Cửa sổ mới (Qt)" đưa bạn quay lại. Để mở thẳng cửa sổ cũ: tùy chọn `--classic`; phiên bản R mở trong cửa sổ cũ. Nếu Qt không khởi động được, cửa sổ cũ sẽ mở
- Cửa sổ Qt mới: thẻ "Lịch sử" (làm lại, chạy, lối tắt, xóa bản sao và nguồn)
- Ảnh nền trong cửa sổ cũ giờ lấp đầy toàn bộ cửa sổ theo chiều rộng và chiều cao (cắt ở mép, điều chỉnh khi đổi kích thước) thay vì nằm nhỏ trên nền trắng
- Cửa sổ Qt mới dùng thử (`Portabilizer-qt.bat`, cần PySide6): các thẻ "Trình chuyển đổi" và "Giao diện", phần tử bán trong suốt, ảnh của riêng bạn hoặc nền chuyển động. Cửa sổ cũ vẫn là cửa sổ chính, cửa sổ mới chưa được đưa vào `Portabilizer.exe`
- "Màu riêng": nền cửa sổ thực sự nhận màu đã chọn, nền trung tính không còn ngả đỏ
- "Giao diện" ở cửa sổ cũ: kích thước giao diện, độ trong suốt cửa sổ, ảnh nền kèm phối màu
- Các chú thích mới hiện chỉ có bằng tiếng Nga
- Trình cài đặt GOG có trò chơi nằm trong `-1.bin`, `-2.bin` (các phần RAR): ở chế độ "Tự động" và "Chỉ giải nén", Portabilizer tự giải nén chúng, không chạy trình cài đặt và không cần quyền quản trị viên
- Quét virus bằng Microsoft Defender: trước khi bắt đầu, tệp nguồn (kèm các phần và `.bin`) hoặc thư mục được quét, và sau khi giải nén, kết quả được quét. Trình cài đặt lồng bên trong được quét trước khi chạy
- Khi có mối đe dọa, bạn có thể xóa tệp, cách ly chúng (do Defender quyết định) hoặc vẫn tiếp tục sau lần xác nhận thứ hai. Nếu quét thất bại, điều đó không được coi là "sạch": chương trình hỏi có tiếp tục không
- Trên dòng lệnh: `--on-threat=stop|delete|quarantine|continue` (mặc định `stop`, `continue` yêu cầu `--yes`) và `--unscanned-ok`
- Các chú thích mới hiện chỉ có bằng tiếng Nga

## v11.6

- Trò chơi X-Ray 1.5: phím điều khiển mặc định được ghi vào `_appdata_\user.ltx` trong lúc tạo, nên các phím hoạt động ngay, không cần vào cài đặt và nhấn "Default". Điều khiển bạn đã tự cấu hình không bị thay đổi
- Các sửa lỗi và thay đổi kỹ thuật nhỏ

## v11.5

- Bản repack Inno Setup / ISDone: nếu ISDone hiện cửa sổ lỗi (ví dụ `Runtime error 202`) nhưng mã thoát vẫn bằng không, việc giải nén trước đây được tính là thành công: chương trình ghi nhớ cấu hình vào `archives.cfg` và xóa thư mục làm việc. Giờ lần chạy như vậy bị tính là thất bại, và thư mục làm việc `ISDone_work` được giữ lại để phân tích
- Nếu Windows không cho phép chạy trình giải nén đã tạo (WinError 5, "Access is denied"), nhật ký giờ hiện lời giải thích rõ ràng thay vì lỗi khó hiểu: trên máy tính có chính sách cấm chạy chương trình mới và đã sửa đổi thì không thể giải nén bản repack ISDone. Phải tạo thư mục portable trên máy tính khác rồi chuyển sang

## v11.4

- Trò chơi Unreal Engine ở bản build Development (exe trong `Binaries\Win64` không có `-Shipping` trong tên) giờ được nhận diện giống như bản Shipping: `Launch.bat` chạy thẳng exe của dự án, không chạy trình khởi chạy ở thư mục gốc vốn đòi cài DirectX và Visual C++ vào hệ thống (ngõ cụt trên máy không có quyền quản trị viên)
- Nếu nguồn là thư mục dự án Unreal và bên cạnh có thư mục `Engine`, Portabilizer lấy cả hai: thư mục dự án (giữ tên gốc) và `Engine` xuất hiện trong `App`. Nếu bên cạnh không có `Engine`, cảnh báo sẽ hiện trong nhật ký và báo cáo: thiếu nó trò chơi đóng ngay sau khi khởi chạy, vì vậy hãy chọn thư mục gốc của bản build (thư mục chứa cả `Engine` lẫn thư mục dự án) hoặc tệp nén của nó

## v11.3

- Mật khẩu cho tệp nén repack Inno Setup / ISDone được tìm tự động: nếu cạnh trình cài đặt có các tệp nén ngoài (`.bin`) và không có `archives.cfg`, Portabilizer trích tập lệnh cài đặt từ trình cài đặt bằng `innounp`, tìm mật khẩu trong đó và ghi `archives.cfg` cạnh trình cài đặt. Các biến thể mật khẩu dự phòng tìm được sẽ ghi vào nhật ký. Sau đó việc giải nén tự tiếp tục
- Giải nén bản repack không còn thất bại vì bộ nhớ: cài đặt `Memory` của srep trong `cls.ini` không bị hạ xuống (ở 50% việc giải nén thất bại với lỗi "broken compressed data")
- Có thể dùng làm nguồn một thư mục chương trình hoặc trò chơi có sẵn, không có trình cài đặt: nó được sao chép vào `App` với thanh tiến trình và nút hủy, exe chính được tìm như thường lệ (bạn có thể tự chỉ định, kể cả đường dẫn đầy đủ bên trong thư mục). Thư mục có trình cài đặt vẫn được xử lý như trước
- Đã thêm nút "Chọn thư mục..." cạnh "Nhiều đĩa...": thư mục được chọn để chuyển thành portable chứ không được mở như tệp nén
- Trò chơi dùng engine X-Ray 1.6 (có `xrRender_R4.dll`): nếu chưa có tệp cài đặt trò chơi `_appdata_\user.ltx`, tệp sẽ được tạo với trình kết xuất DirectX 11. Trình kết xuất DirectX 9 cũ không biên dịch được shader trên một số card đồ họa (đã kiểm chứng trên Intel UHD 630 tích hợp), và trò chơi đóng với lỗi card đồ họa. `user.ltx` đã có thì không bị thay đổi; với card không hỗ trợ DirectX 10/11, chỉ cần đặt `renderer renderer_r1` trong đó
- Văn bản trong cửa sổ lỗi của bộ máy giải nén lại đọc được trong nhật ký: chữ Kirin không còn biến thành dấu hỏi

## v11.2

- Cấu hình tệp nén đã hoạt động (`arc.ini`) được ghi nhớ trong `archives.cfg`: lần sau nó được thử đầu tiên, và không còn những lần thử thất bại thừa kèm cửa sổ lỗi
- Cửa sổ lỗi của bộ máy giải nén được đọc và đóng tự động, văn bản của chúng được đưa vào nhật ký chương trình; khi gặp thông báo phương thức nén không được hỗ trợ, chương trình tự chuyển sang cấu hình tiếp theo
- Bản build phát hành giờ nhúng thêm một công cụ giải nén phụ (`innounp.exe`) vào exe, giống như `innoextract.exe` và 7-Zip đã được nhúng trước đây

## v11.1

- Nếu trò chơi dùng engine cũ không có tệp `fsgame.ltx` (tập lệnh của trình cài đặt tạo nó khi cài, nên ở dạng giải nén không có), Portabilizer tạo một tệp chuẩn ở thư mục gốc của trò chơi. Thiếu nó, những trò chơi như vậy bị sập khi khởi động với `Cannot open file "fsgame.ltx"`. Tệp lưu và nhật ký khi đó nằm trong `App\_appdata_`, tức là bên trong thư mục portable. Bộ này đã được thử trên một trò chơi; nếu bạn có tệp thật, hãy đặt nó thay cho tệp được tạo
- Chọn exe chính thông minh hơn trong thư mục có cả chục tệp: exe có tên khớp với tên chương trình được ưu tiên; khi có cả bản 32-bit và 64-bit thì lấy bản 64-bit; trình biên tập, công cụ cấu hình và máy chủ xếp cuối hàng. Bạn chỉ được hỏi chọn khi các ứng viên thực sự ngang nhau
- Các thư mục `redist`, `prereq`, `directx` và tương tự được coi là thư mục phụ trợ: trình cài đặt trong đó (ví dụ `D3D11Install.exe` ở các bản Steam) không bị nhầm là trò chơi và được liệt kê trong báo cáo thành phần hệ thống
- Tiện ích kiểm thử (`testapp`) và các tệp exe trong thư mục `dedicated`, `server`, `editor` xếp cuối hàng: với trò chơi có nhiều tệp exe trong `bin`, tệp chính được chọn mà không hỏi thêm
- Kiểm tra các phần của trình cài đặt Inno (`name-1.bin`, `name-2.bin`…): các phần thiếu, rỗng và tải chưa xong được nêu tên trong nhật ký trước khi bắt đầu giải nén
- Nếu tìm thấy trình cài đặt thành phần hệ thống (Visual C++, PhysX, DirectX, OpenAL, .NET) bên trong `App`, `Install_redist.bat` được tạo cạnh kết quả: nó cài lần lượt từng cái ở chế độ im lặng (một lần, với quyền quản trị viên, trên máy chạy trò chơi)

## v11.0

- Bảng khuyến nghị không còn im lặng sau khi thất bại: có gợi ý cho trường hợp "không tìm thấy trình cài đặt trên các đĩa" và "cài đặt thất bại", và nếu không có gợi ý sẵn, bảng sẽ nói rõ và chỉ đến nhật ký
- Sau khi chuyển thành portable, chương trình cho bạn biết nếu trong `App` có trình cài đặt thành phần hệ thống (PhysX, Visual C++, DirectX, .NET): cần cài chúng một lần trên máy bạn sẽ chơi, và việc này cần quyền quản trị viên
- Tệp nén không chứa chương trình lẫn trình cài đặt, chỉ có ảnh đĩa (`.iso`), giờ được xử lý như một bộ đĩa trò chơi: các ảnh được giải nén theo thứ tự số và được tìm trình cài đặt. Trước đây tệp nén như vậy kết thúc với lỗi "Không tìm thấy exe chính"
- Ô chọn "Tắt tối ưu hóa toàn màn hình (trò chơi cũ)" (`--nofso` trên dòng lệnh): với tùy chọn này, trò chơi cũ trên Windows 10/11 không còn bị đen màn hình hay nhấp nháy. `Launch.bat` chỉ đặt lớp tương thích cho trò chơi trong thời gian chạy, registry không bị thay đổi và không cần quyền quản trị viên. Nếu exe dùng DirectDraw hoặc Direct3D 8, gợi ý bật tùy chọn này sẽ hiện trong nhật ký và khuyến nghị
- InstallShield: thư mục con cho các nhóm như `Common<Name>` giờ được suy ra từ cấu trúc cabinet (một thư mục cấp cao nhất rỗng mang tên đó), không chỉ cho hai nhóm đã biết. Tập lệnh `setup.inx` bị mã hóa nên đây là phỏng đoán: chương trình ghi chú điều này trong nhật ký. `CommonBundles` và `CommonSettings` đã biết hoạt động như trước
- 110 cụm từ mới được dịch sang tất cả ngôn ngữ của chương trình (gợi ý khi thất bại, báo cáo sau khi chuyển, ô chọn tương thích, chế độ "Nhiều đĩa", nén NTFS và nhiều nữa). Trước đây chúng hiển thị bằng tiếng Nga
- Các tệp `.pyc` và thư mục `__pycache__` đã được xóa khỏi kho mã và `.gitignore` được thêm vào: bộ nhớ đệm Python không còn lọt vào commit
- Các hàng cài đặt ở thẻ "Trình chuyển đổi" (chế độ, khởi chạy, ô chọn) xuống dòng mới nếu cửa sổ hẹp: trước đây một số ô chọn bị cắt mất và không thấy được

## v10.9

- Thay đổi kỹ thuật

## v10.8

- Các tệp dự phòng `Portabilizer.bat` và `Portabilizer (R).bat` đã thông minh hơn. Chúng chạy `Portabilizer.exe`, và nếu máy tính chặn nó (`Access is denied` trên máy tính ở trường và cơ quan), chúng thông báo rồi tự mở Portabilizer qua Python. Việc này cần cài Python có Tkinter và có `portabilizer_v8.py` ở bên cạnh, trong thư mục con `source`, trong `..\source` hoặc ở cấp trên một bậc (trình khởi chạy tự đặt mã nguồn vào `source`)
- `build.bat` và quy trình phát hành lấy các tệp bat này từ `assets\bat`, nên `dist` và tệp nén chứa các tệp giống hệt nhau
- Đã sửa phiên bản trong chương trình: bản 10.7 được build với số 10.6

## v10.7

- Thay đổi kỹ thuật

## v10.6

- Thay đổi kỹ thuật

## v10.5

- Lỗi "Cannot create symbolic link" của 7-Zip (tệp nén từ macOS/Linux) không còn dừng việc giải nén nếu đó là nguyên nhân thất bại duy nhất: Windows không có quyền quản trị viên không tạo các liên kết như vậy, nhưng các tệp khác được giải nén và thế là đủ
- Khởi chạy dự phòng: `Portabilizer.bat` và `Portabilizer (R).bat` giờ nằm cạnh `Portabilizer.exe`. Trên một số máy tính bị hạn chế (ví dụ máy ở cơ quan), exe không mở được bằng nhấp đúp nhưng mở được qua bat

## v10.4

- Loại trình cài đặt mới: đĩa InstallShield (`setup.exe` + `data1.hdr` + `data1.cab`, `data2.cab`...). Tệp được đọc thẳng từ các cabinet, không chạy trình cài đặt và không cần quyền quản trị viên; MD5 được kiểm tra cho từng tệp. Chỉ lấy trò chơi từ đĩa (không có DirectX, Adobe Reader, TeamSpeak và các ngôn ngữ khác), các trình cài đặt như PhysX được đặt vào `App\_redist` và cài một lần trên máy chơi game

## v10.3

- Trò chơi trên đĩa và các loại trình cài đặt mới: trò chơi nhiều đĩa trong một tác vụ bằng nút "Nhiều đĩa..." cạnh ô "Tệp". Thêm lần lượt từng thư mục, tệp nén (zip, 7z, rar) và ảnh iso, thứ tự không quan trọng. Các đĩa được sắp vào thư mục làm việc với tên Latinh (Disc1, Disc2...), nhờ đó hết lỗi 1311 do chữ Kirin trong đường dẫn. Thư mục nguồn không bị thay đổi (bản sao làm việc được tạo bằng hard link). Trình cài đặt có bảng đĩa được tìm tự động, các tệp .cab của đĩa thứ hai được gắn tự động; bản sao làm việc bị xóa sau khi tạo thành công
- Một ảnh `Discs\<label>.iso` được tạo cho mỗi đĩa, nhãn ổ đĩa (TRAOD1, TRAOD2) được lấy từ trình cài đặt chứ không từ tên thư mục
- Đĩa trò chơi không có nhãn ổ đĩa trong msi được nhận biết qua Setup.exe/AutoRun.exe cạnh msi; msi của đĩa được tìm trước trình cài đặt thông thường. Một thư mục đơn (đĩa trò chơi) trong ô "Tệp" được xử lý giống như một đĩa đơn
- Các tệp cài đặt mà trình cài đặt ghi bằng lệnh INI (bảng IniFile) được tạo trong quá trình chuyển đổi đĩa. Ở một trò chơi đó là `Locale.ini`: thiếu nó trò chơi đóng với lỗi `Failed to load 'Locale.ini'`. Khóa registry cho `Registry\keys.txt` được lấy từ `SOFTWARE\...`, không lấy từ liên kết tệp
- Loại mới: trình cài đặt Relic (gameInst.exe + Data\Install.lua). Trò chơi được dựng thẳng từ Data theo danh sách của trình cài đặt (tệp và .zip), không cần bản sao đĩa 8 GB và không chạy gameInst.exe; MD5 được kiểm tra cho từng tệp. Registry (HKCU) được ghi và runtime VC++ 2005 SP1 được thêm vào. Cách này cũng dùng được với đĩa nằm trong tệp nén: tệp được di chuyển (sau khi kiểm tra MD5), dung lượng trống cần thiết xấp xỉ kích thước trò chơi. Khóa sản phẩm không có trong ảnh; nếu trò chơi cần kích hoạt trực tuyến trên máy chủ Relic không còn tồn tại, nội dung có thể vẫn bị khóa
- DirectX và Visual C++: Visual C++ 2005 và 2008 (side-by-side): chương trình đọc manifest của exe, xác định cần phiên bản Microsoft.VC80/VC90 CRT hoặc OpenMP nào và, nếu hệ thống (WinSxS) không có, đặt bộ phù hợp từ thư mục dx cạnh trò chơi. Không cần quyền quản trị viên. Nếu không có phiên bản cần thiết, nhật ký và ghi chú cho biết đó là phiên bản nào. Tích hợp sẵn: VC80 8.0.50727.762 (x86), 8.0.50727.6195 (x86, x64), VC90 9.0.30729.6161 (x86, x64) và OpenMP cho chúng
- Mô-đun mới pzp_lzx.py và pzp_cab.py: đọc tệp cab nén LZX (gói vcredist, msi, exe) bằng Python thuần. tools/collect_sxs.py gom các bộ từ vcredist_*.exe, msi, merge module và zip vào thư mục dx: để thêm phiên bản khác, hãy đưa cho nó vcredist cần thiết
- Các thư viện DirectX/VC++ còn thiếu được tìm không chỉ trong exe mà cả trong các tệp dll bên cạnh (ở một trò chơi, `d3dx9_30.dll` là do dll của engine cần). DX_fix.bat tính đến số bit của trò chơi (x86/x64) và chỉ đặt các thư viện còn thiếu (trước đây luôn lấy x64 và sao chép cả 101 tệp, làm hỏng trò chơi 32-bit)
- Thư mục dx cũng được tìm cạnh Portabilizer.exe, không chỉ bên trong exe; build.bat cảnh báo nếu không tìm thấy dx
- Chế độ R và kích thước kết quả: Chế độ R hoạt động với thư mục và nhiều đĩa. Sau khi xác nhận thành công, thư mục và tệp nguồn (tất cả các phần đối với tệp nén) cùng bản sao tạm bị xóa. Thư mục gốc của ổ đĩa và thư mục người dùng (Downloads, Desktop, Documents) không bao giờ bị xóa. Trong Chế độ R, đĩa Relic không được sao chép mà được chuyển vào App. Mô tả ở thẻ "Phiên bản" và gợi ý trong cửa sổ xác nhận đã được cập nhật
- Hai ô chọn tùy chọn ở thẻ chính (mặc định tắt, lựa chọn được ghi nhớ). "Xóa phần thừa": xóa khỏi App trình cài đặt VC++/DirectX/.NET, trình gỡ cài đặt, tệp msi phụ trợ và tệp Readme bằng ngôn ngữ khác (giữ tiếng Anh), dữ liệu trò chơi không bị đụng đến. "Nén thư mục bằng NTFS": compact /c, trong suốt với trò chơi, không cần quyền quản trị viên; bỏ qua nếu không phải NTFS
- Khác: ảnh chụp màn hình trò chơi: ô chọn "Ảnh chụp trò chơi: TGA sang PNG sau khi thoát" (mặc định tắt). Việc chuyển đổi chỉ chạy sau khi bạn thoát trò chơi, chỉ cho ảnh chụp của trò chơi này, bản gốc được giữ, với giới hạn 60 giây. Tắt bằng cách xóa `Screenshots_PNG.txt` cạnh Launch.bat
- build.bat: nếu không tìm thấy Python và thư mục python_installer (hoặc tools, hoặc cạnh build.bat) có trình cài đặt python-*.exe, quá trình build đề nghị cài nó cho người dùng hiện tại mà không cần quyền quản trị viên. Portabilizer.exe đã hoàn chỉnh không cần Python. Bản thân trình cài đặt không thuộc kho mã

## v10.2

- Trò chơi trên đĩa: bản trò chơi đã vá (TRAOD_P4.exe) được chọn làm exe chính thay cho `Launcher.exe`: không có quyền quản trị viên thì trình khởi chạy đóng lặng lẽ, và Launch.bat "không làm gì cả"
- Ảnh đĩa `Discs\<label>.iso` giờ được tạo cả khi trò chơi nằm trong tệp nén (trước đây bị bỏ qua vì thư mục trình cài đặt nằm trong thư mục đầu ra)

## v10.1

- Trình cài đặt nhiều đĩa: các tệp `.cab` còn thiếu (theo bảng Media, ví dụ `Release.cab` và `Common.cab` từ đĩa 2) được tìm ở bên cạnh, trong các thư mục lân cận và trong tệp nén rồi tự động gắn vào trình cài đặt; nếu thiếu tệp nào, nhật ký nói rõ cần tệp nào và nó nằm ở đĩa nào
- ZIP/tệp nén có nhiều thư mục đĩa (`диск 1`, `диск 2`) được xử lý như một tác vụ: trình cài đặt từ tệp nén chứa trò chơi trên đĩa không còn bị thay bằng `Launcher.exe` từ đĩa

## v10.0

- Chuyển đổi trò chơi trên đĩa. Nếu bạn chọn trình cài đặt `.msi` của một trò chơi cũ trên đĩa, Portabilizer giờ tự làm những việc sau:
- đọc các bảng của nó (nhãn đĩa `TRAOD1`/`TRAOD2`, mục registry, các thư mục "từ đĩa");
- chuyển các tệp "từ đĩa" (ví dụ `Data\Audio`) vào thư mục trò chơi mà không sao chép (không lãng phí dung lượng);
- tạo `Registry\<game>.reg` chứa các cài đặt mà trình cài đặt vẫn ghi (vào registry người dùng, không cần quyền quản trị viên) và `keys.txt`, để giữ cài đặt trò chơi;
- tạo ảnh của đĩa thứ nhất `Discs\<label>.iso` từ thư mục chứa trình cài đặt (nếu có `Data`); Launch.bat gắn nó trước khi chạy và tháo ra sau đó;
- áp dụng các bản vá tương thích đã kiểm chứng cho exe (hiện tại: video VMR9 mặc định cho một engine cũ, thiếu nó trò chơi bị sập ở đoạn giới thiệu trên Windows 10/11); bản gốc được lưu thành `.bak`
- Nếu không có trình cài đặt (thư mục trò chơi có sẵn), nhật ký hiện gợi ý về exe: nó đọc các khóa registry nào và có kiểm tra đĩa hay không
- Đã sửa: `{ROOT}` trong `.reg` bị thay bằng dấu gạch chéo ngược đơn (`.reg` cần dấu kép); các cài đặt đã lưu giờ được nạp trước các tệp `.reg` chính, nên đường dẫn vẫn đúng sau khi di chuyển thư mục
- Ghi chú về chuyển đổi đĩa: `docs/AoD_notes.md`

## v9.4

- Trò chơi đĩa cũ: thư mục làm việc khi khởi chạy. Nếu exe nằm trong `bin` và có `data` cạnh `bin`, Launch.bat chạy trò chơi từ thư mục gốc cài đặt (nếu không, nó không tìm thấy dữ liệu và bị sập khi đang tải)
- Thư mục `Discs` cạnh Launch.bat: các ảnh `*.iso` trong đó được gắn trước khi chạy và tháo sau khi chương trình thoát (giống "Mount" trong Explorer, không cần quyền quản trị viên)
- Thư mục `Registry` cạnh Launch.bat: các tệp `*.reg` được nạp vào registry người dùng trước khi chạy (`{ROOT}` trong đó được thay bằng đường dẫn đến thư mục portable); các khóa trong `Registry\keys.txt` được lưu vào `Registry\saved` sau khi thoát và nạp ở lần sau
- `Portable.ps1` được tạo cho việc này; không có thư mục `Discs` và `Registry` thì Launch.bat hoạt động như trước

## v9.3.5

- Exe chính: các công cụ phụ trợ của InstallShield (_ISDel.exe và tương tự) không còn bị chọn làm chương trình

## v9.3.4

- MSI: trước khi giải nén, chương trình kiểm tra những tệp không nén nào còn thiếu cạnh msi (ví dụ không đủ tệp của đĩa thứ hai). Các tệp đó được bỏ qua, phần còn lại được giải nén; danh sách tệp bị bỏ qua được ghi vào nhật ký

## v9.3.3

- MSI: các tệp của thành phần DirectX9 (thư mục DirectX9 trên đĩa) được bỏ qua khi giải nén, nếu không msiexec thất bại với lỗi 1309

## v9.3.2

- Gói MSI cần engine InstallScript (isscript.msi, yêu cầu quyền quản trị viên): việc trích xuất không cài đặt giờ được thử lại trên bản sao tạm của gói không có các hành động InstallScript. msiexec.log vẫn nằm trong thư mục kết quả

## v9.3.1

- Đã sửa việc trích xuất MSI không cài đặt: msiexec nhận tham số TARGETDIR sai định dạng (khi đường dẫn có dấu cách) và hiện trợ giúp thay vì làm việc

## v9.3

- Thẻ mới "Ảnh ISO": tạo ảnh ISO với nhãn ổ đĩa cần thiết (ví dụ TRAOD1) từ thư mục chứa các tệp của đĩa. Dành cho trò chơi cũ yêu cầu đưa đĩa vào: ảnh được gắn bằng nhấp chuột phải "Mount" (Windows 10 và 11), xuất hiện như ổ DVD với nhãn đó, và trò chơi nhìn thấy "đĩa"
- Ảnh được tạo không cần chương trình bên thứ ba (ISO 9660 và Joliet: tên dài và Unicode, tệp đến 4 GB)
- Đã dịch sang cả 34 ngôn ngữ

## v9.2

- Lối tắt trên màn hình nền: sau khi tạo xong, Portabilizer hỏi có tạo lối tắt không. Nhấp đúp vào nó sẽ chạy chương trình từ thư mục portable
- Biểu tượng lối tắt được lấy từ chính chương trình; nếu exe không có biểu tượng, dùng tệp .ico gần đó hoặc biểu tượng trong autorun.inf của đĩa
- Thư mục kết quả có Create_Shortcut.bat: nếu thư mục bị di chuyển, hãy chạy nó và lối tắt được tạo lại. Thẻ "Lịch sử" có nút "Lối tắt trên màn hình nền" cho các thư mục đã tạo
- Đã sửa: cửa sổ "Mở"/"Lưu" trong chương trình portable không còn hiện "Location is not available". Launch.bat giờ tạo các thư mục Desktop, Downloads, Music, Pictures, Videos và Saved Games trong Data (trước đây chúng không tồn tại, mà Windows lại mở hộp thoại đúng ở đó). Với thư mục đã tạo, chỉ cần tạo lại Launch.bat bằng chế độ "Chỉ Launch.bat" hoặc tự tạo các thư mục này trong Data
- Đã dịch sang cả 34 ngôn ngữ

## v9.1

- Ngôn ngữ giao diện: tab «Ngôn ngữ» (có biểu tượng quả địa cầu), giống như trong cài đặt Windows: mỗi ngôn ngữ được hiển thị bằng tên riêng của nó, bên dưới là tên bằng ngôn ngữ giao diện. Cửa sổ, gợi ý, nhật ký, hộp thoại và lịch sử đều đã được dịch. Khi đổi ngôn ngữ, cửa sổ sẽ khởi động lại; cài đặt của bạn được giữ nguyên
- Ngôn ngữ: 34 (русский, English, Eesti, Français, Español, Deutsch, Italiano, Português, Nederlands, Polski, Українська, Svenska, Suomi, Türkçe, 中文, 日本語, 한국어, العربية, Čeština, Română, Magyar, Ελληνικά, עברית, हिन्दी, Indonesia, Tiếng Việt, ไทย, Български, Српски, Hrvatski, Latviešu, Lietuvių, Norsk, Dansk)
- Lần chạy đầu tiên sẽ dùng ngôn ngữ của Windows (nếu có trong số các ngôn ngữ đã dịch), nếu không thì dùng tiếng Anh
- Tệp portabilizer.log vẫn được ghi bằng tiếng Nga, giúp dễ xử lý lỗi hơn

## v9.0

- Không cần cài thư viện: chương trình tự nhận biết game hoặc ứng dụng cần thư viện nào và đề nghị đặt chúng cạnh exe (các tệp được tích hợp sẵn trong Portabilizer)
- DirectX: bản June 2010 và các bản cũ 2005-2009 (d3dx9_24…43, d3dx10, XACT, XAudio, xinput) cho game cũ
- Visual C++ 2010, 2012, 2013 và 2015-2022, OpenAL (cùng với wrap_oal.dll)
- Các bộ Cab mà chương trình không tự đọc được sẽ không còn bị bỏ qua: việc giải nén do expand.exe đảm nhận (Windows)
- Bộ thư viện được tạo bằng tập lệnh tools/collect_redist.bat

## v8.9

- Chế độ R: exe thông thường không còn được sao chép mà được chuyển vào thư mục App. Trên cùng một ổ đĩa việc này diễn ra tức thì và không cần thêm dung lượng (trước đây khi chạy cần gấp đôi dung lượng)
- Với tệp nén và trình cài đặt, Chế độ R vẫn cần dung lượng: chúng được giải nén trước, rồi mới xóa nguồn. Bạn có thể giải nén sang ổ đĩa khác bằng trường «Đích»
- Gợi ý và cửa sổ xác nhận của Chế độ R đã được cập nhật
- Biểu tượng bút pixel (xanh cho bản thông thường, đỏ cho R) với giao diện «Cổ điển (hệ thống)»; các giao diện khác giữ biểu tượng mượt

## v8.8

- Kiểm tra cập nhật: chương trình tự kiểm tra GitHub Releases và báo khi có phiên bản mới (có thể tắt bằng hộp kiểm trên tab «Phiên bản»)
- Hoạt động tốt hơn với Portabilizer Launcher: phiên bản dạng danh sách, mô tả «có gì mới», cài đặt chỉ một cú nhấp

## v8.7

- Giao diện: sáng, tối, giao diện đỏ cho Chế độ R, chọn màu của riêng bạn
- Tự động tìm 7-Zip đã cài
- Thư viện DirectX có sẵn trong chương trình (hiện hộp thoại nếu game thiếu chúng)
- Chạy không cần yêu cầu UAC cho các chương trình đòi quyền quản trị
- Đã xóa một gợi ý trùng lặp về bộ nhớ
