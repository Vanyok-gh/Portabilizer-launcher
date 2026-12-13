# Yang baru di Portabilizer

## v11.9

- Teks baru program telah diterjemahkan ke semua bahasa antarmuka
- Jendela Qt: label, tombol, dan dialog yang tetap berbahasa Rusia kini diterjemahkan

## v11.8

- Jendela Qt: Mode R (radikal) kini berfungsi langsung di jendela baru, tidak perlu membuka jendela lama. Versi dipilih di tab "Versi", jendela berubah menjadi merah, dan konfirmasi diminta sebelum sumber dihapus. Beberapa folder atau disk dimasukkan di kolom "File atau folder" dengan pemisah " | " (dalam Mode R, tombol "Folder..." menambahkan folder ke daftar). Pintasan "Portabilizer (R)" membuka jendela Qt langsung dalam Mode R
- Jendela Qt: latar belakang "Gelombang" (gelombang lembut seperti screensaver konsol, tanpa awal dan akhir; ini bawaan, bisa diganti dengan bercak warna). Tombol "Mode lengkap" dipindahkan dari sudut jendela ke tab "Tampilan" dan kini bernama "Versi lama"
- Jendela Qt: latar belakang animasi. Tombol "Tambahkan gambar animasi" (GIF, WebP, APNG); secara opsional akhir klip memudar halus ke awal sehingga sambungannya tidak terlihat. Klip dimuat ke memori dengan batas sekitar 256 MB
- Pintasan: setelah dibuat, ikon desktop disegarkan, dan jika pintasan gagal dibuat, alasannya ditulis ke log
- Game X-Ray dari GOG: bahasa game (sulih suara dan teks) dipindahkan dari `languages` ke `localization`, seperti yang dilakukan penginstal. Tanpa ini game mogok pada intro dengan layar hitam
- Di akhir pekerjaan, log menampilkan berapa lama setiap tahap berlangsung
- Pemindaian virus lebih cepat: arsipnya sendiri tidak dipindai (hasil ekstraksinya dipindai, sebelum apa pun darinya dijalankan), dan `Extracted_archive` yang sudah dipindai tidak dipindai lagi di akhir
- Game X-Ray dari penginstal GOG: game tertutup tepat setelah dijalankan karena `fsgame.ltx` tidak memiliki jalur simpanan dan log (penginstal yang menambahkannya). Portabilizer kini menambahkannya sendiri, file sebelumnya disimpan sebagai `fsgame.ltx.orig`. Untuk folder yang sudah dibuat, jalankan mode "Hanya Launch.bat"
- Menghubungkan antivirus eksternal (MalwareTrace dan lainnya) melalui protokol 1-10, yang dijelaskan di `docs/ANTIVIRUS_PROTOCOL.md`: Portabilizer mengirim file kepadanya (`--check <path> --json`), melanjutkan jika "bersih", berhenti sejenak jika "mencurigakan" (buka antivirus / lanjutkan dengan risiko sendiri / hentikan), dan berhenti jika ada ancaman. Jika tidak ada antivirus atau antivirus tidak menjawab sesuai protokol, pemindaian Microsoft Defender bekerja seperti sebelumnya

## v11.7

- Arsip rilis kini berisi folder `source` dengan kode sumber: jika komputer memblokir `Portabilizer.exe`, `Portabilizer.bat` menjalankan program melalui Python sendiri (sebelumnya muncul pesan bahwa `portabilizer_v8.py` tidak ada)
- Jendela Qt: setelah bahasa diganti, program dimulai ulang dalam Qt (sebelumnya jendela lama yang terbuka); daftar bahasa terbaca dengan tema apa pun
- Kotak centang baru "X-Ray: ganti fsgame.ltx dengan yang standar" (di kedua jendela, opsi `--force-fsgame`): cadangan jika game gagal dimulai karena jalur di fsgame.ltx, yang berbeda antar distribusi. File sebelumnya disimpan sebagai fsgame.ltx.orig, folder data dibuat di App\\_appdata_
- Jendela Qt: ditambahkan tab "Diagnostik", "Versi" (cek pembaruan), "Image ISO" dan "Bahasa". Bahasa kini juga diterapkan di jendela baru. Mode R dan "Beberapa disk" dibuka dengan tombol "Mode lengkap"
- Game X-Ray: jika folder data dari `fsgame.ltx` (`$app_data_root$`: simpanan, log, pengaturan) tidak ada, Portabilizer membuatnya. Tanpa folder itu game tertutup tepat setelah dimulai dengan kesalahan `assertion failed: path_exist($app_data_root$)`. Untuk folder yang sudah dibuat, jalankan mode "Hanya Launch.bat"
- Jendela Qt: pengaturannya sama dengan di jendela lengkap. "Tampilan": tema (termasuk tema buatan Anda sendiri dan tema merah untuk R), "Warna sendiri", ukuran antarmuka, transparansi jendela, penyesuaian warna dengan gambar. "Konverter": mode peluncuran (UAC) dan kotak centang (TGA ke PNG, nonaktifkan optimasi layar penuh, hapus yang tidak perlu, kompresi NTFS). Teks baru untuk saat ini hanya dalam bahasa Rusia
- Portabilizer.exe kini membuka jendela Qt baru (PySide6 tertanam di dalam exe). Tombol "Mode lengkap" membuka jendela lama dengan semua tab, dan di sana "Tampilan" -> "Jendela baru (Qt)" membawa Anda kembali. Untuk membuka jendela lama secara langsung: opsi `--classic`; versi R terbuka di jendela lama. Jika Qt gagal dimulai, jendela lama yang terbuka
- Jendela Qt baru: tab "Riwayat" (ulangi, jalankan, pintasan, hapus salinan dan sumber)
- Gambar latar di jendela lama kini mengisi seluruh jendela selebar dan setingginya (dipotong di tepi, disesuaikan saat ukuran diubah), bukan lagi kecil di atas latar putih
- Jendela Qt baru versi percobaan (`Portabilizer-qt.bat`, memerlukan PySide6): tab "Konverter" dan "Tampilan", elemen tembus pandang, gambar Anda sendiri atau latar bergerak. Jendela lama tetap menjadi yang utama, yang baru belum disertakan di `Portabilizer.exe`
- "Warna sendiri": latar jendela benar-benar memakai warna yang dipilih, latar netral tidak lagi kemerahan
- "Tampilan" di jendela lama: ukuran antarmuka, transparansi jendela, gambar latar dengan penyesuaian warna
- Teks baru untuk saat ini hanya dalam bahasa Rusia
- Penginstal GOG dengan game di dalam `-1.bin`, `-2.bin` (volume RAR): dalam mode "Otomatis" dan "Hanya ekstrak", Portabilizer mengekstraknya sendiri, tanpa menjalankan penginstal dan tanpa hak administrator
- Pemindaian virus dengan Microsoft Defender: sebelum pekerjaan dimulai, file sumber (beserta volume dan `.bin`) atau folder dipindai, dan setelah ekstraksi hasilnya dipindai. Penginstal bersarang dipindai sebelum dijalankan
- Jika ada ancaman, Anda dapat menghapus file, mengarantinanya (Defender yang memutuskan), atau tetap melanjutkan dengan konfirmasi kedua. Jika pemindaian gagal, hasilnya tidak dianggap "bersih": program menanyakan apakah akan melanjutkan
- Di baris perintah: `--on-threat=stop|delete|quarantine|continue` (bawaan `stop`, `continue` memerlukan `--yes`) dan `--unscanned-ok`
- Teks baru untuk saat ini hanya dalam bahasa Rusia

## v11.6

- Game X-Ray 1.5: kontrol bawaan ditulis ke `_appdata_\user.ltx` saat pembuatan, sehingga tombol langsung berfungsi, tanpa perlu masuk ke pengaturan dan mengeklik "Default". Kontrol yang sudah Anda atur tidak diubah
- Perbaikan dan perubahan teknis kecil

## v11.5

- Repack Inno Setup / ISDone: jika ISDone menampilkan jendela kesalahan (misalnya `Runtime error 202`) tetapi kode keluar tetap nol, ekstraksi dulu dianggap berhasil: program mengingat konfigurasi di `archives.cfg` dan menghapus folder kerja. Kini proses seperti itu dianggap gagal, dan folder kerja `ISDone_work` disimpan untuk dianalisis
- Jika Windows tidak mengizinkan pengekstrak yang dibuat untuk berjalan (WinError 5, "Access is denied"), log kini menampilkan penjelasan yang jelas, bukan kesalahan yang membingungkan: di komputer dengan kebijakan yang melarang menjalankan program baru dan yang diubah, ekstraksi repack ISDone tidak mungkin dilakukan. Folder portabel harus dibuat di komputer lain lalu dipindahkan

## v11.4

- Game Unreal Engine dalam build Development (exe di `Binaries\Win64` tanpa `-Shipping` pada namanya) kini dikenali sama seperti Shipping: `Launch.bat` menjalankan exe proyek secara langsung, bukan peluncur di root yang meminta memasang DirectX dan Visual C++ ke sistem (jalan buntu di komputer tanpa hak administrator)
- Jika sumbernya adalah folder proyek Unreal dan ada folder `Engine` di sebelahnya, Portabilizer mengambil keduanya: folder proyek (dengan nama aslinya) dan `Engine` muncul di `App`. Jika tidak ada `Engine` di sebelahnya, peringatan muncul di log dan laporan: tanpanya game tertutup tepat setelah dijalankan, jadi pilih root build (folder yang berisi `Engine` sekaligus folder proyek) atau arsipnya

## v11.3

- Kata sandi arsip repack Inno Setup / ISDone ditemukan otomatis: jika ada arsip eksternal (`.bin`) di sebelah penginstal dan tidak ada `archives.cfg`, Portabilizer mengekstrak skrip pemasangan dari penginstal dengan `innounp`, menemukan kata sandi di dalamnya, dan menulis `archives.cfg` di sebelah penginstal. Varian kata sandi cadangan yang ditemukan ditulis ke log. Setelah itu ekstraksi berlanjut sendiri
- Ekstraksi repack tidak lagi gagal karena memori: pengaturan `Memory` milik srep di `cls.ini` tidak diturunkan (pada 50% ekstraksi gagal dengan kesalahan "broken compressed data")
- Folder siap pakai berisi program atau game, tanpa penginstal, dapat digunakan sebagai sumber: folder itu disalin ke `App` dengan bilah kemajuan dan pembatalan, exe utama dicari seperti biasa (Anda bisa menentukan sendiri, termasuk jalur lengkap di dalam folder). Folder dengan penginstal tetap diproses seperti sebelumnya
- Tombol "Pilih folder..." ditambahkan di sebelah "Beberapa disk...": folder dipilih untuk diporting, bukan dibuka sebagai arsip
- Game mesin X-Ray 1.6 (dengan `xrRender_R4.dll`): jika file pengaturan game `_appdata_\user.ltx` belum ada, file itu dibuat dengan renderer DirectX 11. Renderer DirectX 9 yang lama gagal mengompilasi shader pada sebagian kartu grafis (diverifikasi pada Intel UHD 630 terintegrasi), dan game tertutup dengan kesalahan kartu grafis. `user.ltx` yang sudah ada tidak diubah; untuk kartu tanpa DirectX 10/11 cukup atur `renderer renderer_r1` di dalamnya
- Teks jendela kesalahan mesin ekstraksi kembali terbaca di log: huruf Kiril tidak lagi berubah menjadi tanda tanya

## v11.2

- Konfigurasi arsip yang berhasil (`arc.ini`) diingat di `archives.cfg`: lain kali ia dicoba pertama, dan tidak ada lagi percobaan gagal yang tidak perlu dengan jendela kesalahan
- Jendela kesalahan mesin ekstraksi dibaca dan ditutup otomatis, teksnya masuk ke log program; pada pesan metode kompresi yang tidak didukung, program beralih sendiri ke konfigurasi berikutnya
- Build rilis kini menanamkan satu lagi alat bantu ekstraksi (`innounp.exe`) ke dalam exe, sama seperti `innoextract.exe` dan 7-Zip ditanamkan sebelumnya

## v11.1

- Jika game dengan mesin lama tidak memiliki file `fsgame.ltx` (skrip penginstal membuatnya saat pemasangan, sehingga tidak ada dalam bentuk hasil ekstraksi), Portabilizer membuat file standar di root game. Tanpanya game seperti itu mogok saat dimulai dengan `Cannot open file "fsgame.ltx"`. Simpanan dan log kemudian masuk ke `App\_appdata_`, yaitu di dalam folder portabel. Set ini diuji pada satu game; jika Anda memiliki file aslinya, letakkan menggantikan file yang dibuat
- Pemilihan exe utama yang lebih cerdas di folder berisi belasan file: exe yang namanya cocok dengan nama program diprioritaskan; jika ada salinan 32-bit dan 64-bit, yang 64-bit diambil; editor, konfigurator, dan server ditempatkan di akhir antrean. Anda diminta memilih hanya jika kandidatnya benar-benar setara
- Folder `redist`, `prereq`, `directx` dan sejenisnya diperlakukan sebagai folder pendukung: penginstal di dalamnya (misalnya `D3D11Install.exe` pada versi Steam) tidak dianggap sebagai game dan dicantumkan dalam laporan komponen sistem
- Utilitas uji (`testapp`) dan file exe dari folder `dedicated`, `server`, `editor` ditempatkan di akhir antrean: untuk game dengan beberapa file exe di `bin`, yang utama dipilih tanpa pertanyaan tambahan
- Pemeriksaan bagian penginstal Inno (`name-1.bin`, `name-2.bin`…): bagian yang hilang, kosong, atau terunduh sebagian disebutkan di log sebelum ekstraksi dimulai
- Jika penginstal komponen sistem (Visual C++, PhysX, DirectX, OpenAL, .NET) ditemukan di dalam `App`, `Install_redist.bat` dibuat di sebelah hasil: ia memasangnya satu per satu secara senyap (sekali, sebagai administrator, di komputer yang menjalankan game)

## v11.0

- Panel rekomendasi tidak lagi diam setelah kegagalan: ada petunjuk untuk kasus "penginstal tidak ditemukan pada disk" dan "pemasangan gagal", dan jika tidak ada petunjuk siap pakai, panel menyatakannya dan mengarahkan ke log
- Setelah porting, program memberi tahu jika ada penginstal komponen sistem (PhysX, Visual C++, DirectX, .NET) di dalam `App`: komponen itu perlu dipasang sekali di komputer tempat Anda akan bermain, dan ini memerlukan hak administrator
- Arsip yang tidak berisi program maupun penginstal, hanya image disk (`.iso`), kini ditangani sebagai satu set disk game: image diekstrak sesuai urutan nomor lalu dicari penginstalnya. Sebelumnya arsip seperti itu berakhir dengan kesalahan "Exe utama tidak ditemukan"
- Kotak centang "Nonaktifkan optimasi layar penuh (game lama)" (`--nofso` di baris perintah): dengan opsi ini game lama di Windows 10/11 tidak lagi menjadi hitam atau berkedip. `Launch.bat` mengatur lapisan kompatibilitas untuk game hanya selama game berjalan, registri tidak diubah dan hak administrator tidak diperlukan. Jika exe memakai DirectDraw atau Direct3D 8, petunjuk untuk mengaktifkannya muncul di log dan rekomendasi
- InstallShield: subfolder untuk grup seperti `Common<Name>` kini diturunkan dari struktur kabinet (folder tingkat atas kosong dengan nama itu), tidak hanya untuk dua grup yang dikenal. Skrip `setup.inx` terenkripsi, jadi ini tebakan: program mencatatnya di log. `CommonBundles` dan `CommonSettings` yang dikenal bekerja seperti sebelumnya
- 110 frasa baru diterjemahkan ke semua bahasa program (petunjuk kegagalan, laporan pasca-porting, kotak centang kompatibilitas, mode "Beberapa disk", kompresi NTFS, dan lainnya). Sebelumnya frasa itu ditampilkan dalam bahasa Rusia
- File `.pyc` dan folder `__pycache__` dihapus dari repositori dan `.gitignore` ditambahkan: cache Python tidak lagi masuk ke commit
- Baris pengaturan di tab "Konverter" (mode, peluncuran, kotak centang) berpindah ke baris baru jika jendela sempit: sebelumnya sebagian kotak centang terpotong dan tidak terlihat

## v10.9

- Perubahan teknis

## v10.8

- `Portabilizer.bat` dan `Portabilizer (R).bat` cadangan menjadi lebih cerdas. Keduanya menjalankan `Portabilizer.exe`, dan jika komputer memblokirnya (`Access is denied` di komputer sekolah dan kantor), keduanya memberitahukannya lalu membuka Portabilizer melalui Python sendiri. Ini memerlukan Python dengan Tkinter terpasang serta `portabilizer_v8.py` di sebelahnya, di subfolder `source`, di `..\source`, atau satu tingkat di atas (peluncur menaruh sendiri kode sumber ke `source`)
- `build.bat` dan proses rilis mengambil file bat ini dari `assets\bat`, sehingga `dist` dan arsip berisi file yang identik
- Versi di dalam program diperbaiki: rilis 10.7 dibuat dengan nomor 10.6

## v10.7

- Perubahan teknis

## v10.6

- Perubahan teknis

## v10.5

- Kesalahan 7-Zip "Cannot create symbolic link" (arsip dari macOS/Linux) tidak lagi menghentikan ekstraksi jika itu satu-satunya penyebab kegagalan: Windows tanpa hak administrator tidak membuat tautan seperti itu, tetapi file lainnya terekstrak dan itu sudah cukup
- Peluncuran cadangan: `Portabilizer.bat` dan `Portabilizer (R).bat` kini berada di sebelah `Portabilizer.exe`. Di sebagian komputer yang dibatasi (misalnya komputer kantor), exe tidak terbuka dengan klik ganda tetapi terbuka lewat bat

## v10.4

- Jenis penginstal baru: disk InstallShield (`setup.exe` + `data1.hdr` + `data1.cab`, `data2.cab`...). File dibaca langsung dari kabinet, tanpa menjalankan penginstal dan tanpa hak administrator; MD5 diperiksa untuk setiap file. Hanya game yang diambil dari disk (tanpa DirectX, Adobe Reader, TeamSpeak, dan bahasa lain), penginstal seperti PhysX ditaruh di `App\_redist` dan dipasang sekali di komputer game

## v10.3

- Game disk dan jenis penginstal baru: game di beberapa disk dalam satu tugas dengan tombol "Beberapa disk..." di sebelah kolom "File". Tambahkan folder, arsip (zip, 7z, rar), dan image iso satu per satu, urutannya tidak penting. Disk disusun di folder kerja dengan nama Latin (Disc1, Disc2...), yang menghilangkan kesalahan 1311 akibat huruf Kiril di jalur. Folder sumber tidak diubah (salinan kerja dibuat dengan hard link). Penginstal yang memiliki tabel disk ditemukan otomatis, file .cab dari disk kedua dilampirkan otomatis; salinan kerja dihapus setelah pembuatan berhasil
- Image `Discs\<label>.iso` dibuat untuk setiap disk, label volume (TRAOD1, TRAOD2) diambil dari penginstal, bukan dari nama folder
- Disk game tanpa label volume di msi dikenali dari Setup.exe/AutoRun.exe di sebelah msi; msi disk dicari sebelum penginstal biasa. Satu folder (disk game) di kolom "File" diproses sama seperti satu disk
- File pengaturan yang ditulis penginstal dengan perintah INI (tabel IniFile) dibuat saat konversi disk. Pada satu game file itu adalah `Locale.ini`: tanpanya game tertutup dengan kesalahan `Failed to load 'Locale.ini'`. Kunci registri untuk `Registry\keys.txt` diambil dari `SOFTWARE\...`, bukan dari asosiasi file
- Jenis baru: penginstal Relic (gameInst.exe + Data\Install.lua). Game disusun langsung dari Data mengikuti daftar penginstal (file dan .zip), tanpa salinan disk 8 GB dan tanpa menjalankan gameInst.exe; MD5 diperiksa untuk setiap file. Registri (HKCU) ditulis dan runtime VC++ 2005 SP1 ditambahkan. Ini juga berfungsi untuk disk di dalam arsip: file dipindahkan (setelah pemeriksaan MD5), ruang kosong yang diperlukan kira-kira sebesar game. Kunci produk tidak disertakan dalam image; jika game memerlukan aktivasi online pada server Relic yang sudah tidak ada, kontennya mungkin tetap terkunci
- DirectX dan Visual C++: Visual C++ 2005 dan 2008 (side-by-side): program membaca manifes exe, mengetahui versi Microsoft.VC80/VC90 CRT atau OpenMP mana yang diperlukan, dan jika tidak ada di sistem (WinSxS), menaruh set yang cocok dari folder dx di sebelah game. Hak administrator tidak diperlukan. Jika versi yang diperlukan tidak tersedia, log dan catatan menyebutkan versinya. Tertanam: VC80 8.0.50727.762 (x86), 8.0.50727.6195 (x86, x64), VC90 9.0.30729.6161 (x86, x64) beserta OpenMP untuknya
- Modul baru pzp_lzx.py dan pzp_cab.py: membaca file cab dengan kompresi LZX (paket vcredist, msi, exe) dalam Python murni. tools/collect_sxs.py mengumpulkan set dari vcredist_*.exe, msi, merge module, dan zip ke folder dx: untuk menambah versi lain, berikan vcredist yang diperlukan
- Pustaka DirectX/VC++ yang hilang dicari tidak hanya di exe tetapi juga di file dll di sebelahnya (pada satu game, `d3dx9_30.dll` diperlukan oleh dll mesin). DX_fix.bat memperhitungkan bit game (x86/x64) dan hanya menaruh pustaka yang hilang (sebelumnya selalu mengambil x64 dan menyalin semua 101 file, yang merusak game 32-bit)
- Folder dx juga dicari di sebelah Portabilizer.exe, tidak hanya di dalam exe; build.bat memberi peringatan jika dx tidak ditemukan
- Mode R dan ukuran hasil: Mode R bekerja dengan folder dan beberapa disk. Setelah keberhasilan terverifikasi, folder dan file sumber (semua volume untuk arsip) serta salinan sementara dihapus. Root disk dan folder pengguna (Downloads, Desktop, Documents) tidak pernah dihapus. Dalam Mode R, disk Relic tidak disalin tetapi dipindahkan ke App. Deskripsi di tab "Versi" dan petunjuk di jendela konfirmasi diperbarui
- Dua kotak centang opsional di tab utama (nonaktif secara bawaan, pilihan diingat). "Hapus yang tidak perlu": menghapus penginstal VC++/DirectX/.NET, uninstaller, file msi pendukung, dan file Readme dalam bahasa lain (bahasa Inggris tetap) dari App, data game tidak disentuh. "Kompres folder dengan NTFS": compact /c, transparan bagi game, tidak perlu hak administrator; dilewati pada non-NTFS
- Lainnya: tangkapan layar game: kotak centang "Tangkapan layar game: TGA ke PNG setelah keluar" (nonaktif secara bawaan). Konversi berjalan hanya setelah Anda keluar dari game, hanya untuk tangkapan layar game ini, aslinya disimpan, dengan batas 60 detik. Dimatikan dengan menghapus `Screenshots_PNG.txt` di sebelah Launch.bat
- build.bat: jika Python tidak ditemukan dan folder python_installer (atau tools, atau di sebelah build.bat) berisi penginstal python-*.exe, proses build menawarkan untuk memasangnya bagi pengguna saat ini tanpa hak administrator. Portabilizer.exe yang sudah jadi tidak memerlukan Python. Penginstalnya sendiri bukan bagian dari repositori

## v10.2

- Game disk: build game yang sudah dipatch (TRAOD_P4.exe) dipilih sebagai exe utama, bukan `Launcher.exe`: tanpa hak administrator peluncur tertutup tanpa pesan, dan Launch.bat "tidak melakukan apa-apa"
- Image disk `Discs\<label>.iso` kini juga dibuat ketika game berada di dalam arsip (sebelumnya dilewati karena folder penginstal berada di dalam folder keluaran)

## v10.1

- Penginstal multi-disk: file `.cab` yang hilang (menurut tabel Media, misalnya `Release.cab` dan `Common.cab` dari disk 2) dicari di sebelahnya, di folder tetangga, dan di dalam arsip, lalu dilampirkan ke penginstal secara otomatis; jika suatu file tidak ada, log menyatakan dengan jelas file mana yang diperlukan dan di disk mana ia berada
- ZIP/arsip dengan beberapa folder disk (`диск 1`, `диск 2`) diproses sebagai satu tugas: penginstal dari arsip berisi game disk tidak lagi digantikan oleh `Launcher.exe` dari disk

## v10.0

- Konversi game disk. Jika Anda memilih penginstal `.msi` dari game lama di disk, Portabilizer kini melakukan hal berikut sendiri:
- membaca tabelnya (label disk `TRAOD1`/`TRAOD2`, entri registri, folder "dari disk");
- memindahkan file "dari disk" (misalnya `Data\Audio`) ke folder game tanpa menyalinnya (tidak ada ruang yang terbuang);
- membuat `Registry\<game>.reg` berisi pengaturan yang dulu ditulis penginstal (ke registri pengguna, tidak perlu hak administrator) serta `keys.txt`, sehingga pengaturan game tersimpan;
- membuat image disk pertama `Discs\<label>.iso` dari folder yang berisi penginstal (jika ada `Data`); Launch.bat memasangnya (mount) sebelum dijalankan dan melepasnya sesudahnya;
- menerapkan patch kompatibilitas terverifikasi ke exe (saat ini: video VMR9 sebagai bawaan untuk satu mesin lama, yang tanpanya game mogok pada intro di Windows 10/11); aslinya disimpan sebagai `.bak`
- Jika tidak ada penginstal (folder game siap pakai), log menampilkan petunjuk tentang exe: kunci registri mana yang dibacanya dan apakah ia memeriksa keberadaan disk
- Diperbaiki: `{ROOT}` di `.reg` diganti dengan garis miring terbalik tunggal (`.reg` memerlukan yang ganda); pengaturan tersimpan kini dimuat sebelum file `.reg` utama, sehingga jalur tetap benar setelah folder dipindahkan
- Catatan konversi disk: `docs/AoD_notes.md`

## v9.4

- Game disk lama: folder kerja saat peluncuran. Jika exe berada di `bin` dan ada `data` di sebelah `bin`, Launch.bat menjalankan game dari root instalasi (jika tidak, game tidak menemukan datanya dan mogok saat memuat)
- Folder `Discs` di sebelah Launch.bat: image `*.iso` di dalamnya dipasang sebelum dijalankan dan dilepas setelah program keluar (seperti "Mount" di Explorer, tidak perlu hak administrator)
- Folder `Registry` di sebelah Launch.bat: file `*.reg` dimuat ke registri pengguna sebelum dijalankan (`{ROOT}` di dalamnya diganti dengan jalur ke folder portabel); kunci dari `Registry\keys.txt` disimpan ke `Registry\saved` setelah keluar dan dimuat lain kali
- `Portable.ps1` dibuat untuk keperluan ini; tanpa folder `Discs` dan `Registry`, Launch.bat bekerja seperti sebelumnya

## v9.3.5

- Exe utama: alat bantu layanan InstallShield (_ISDel.exe dan sejenisnya) tidak lagi dipilih sebagai program

## v9.3.4

- MSI: sebelum ekstraksi, diperiksa file tak terkompresi mana yang tidak ada di sebelah msi (misalnya tidak semua file disk kedua). File tersebut dilewati, sisanya diekstrak; daftar file yang dilewati ditulis ke log

## v9.3.3

- MSI: file komponen DirectX9 (folder DirectX9 di disk) dilewati saat ekstraksi, tanpa itu msiexec gagal dengan kesalahan 1309

## v9.3.2

- Paket MSI yang memerlukan mesin InstallScript (isscript.msi, butuh hak administrator): ekstraksi tanpa pemasangan kini dicoba ulang pada salinan sementara paket tanpa tindakan InstallScript. msiexec.log tetap berada di folder hasil

## v9.3.1

- Memperbaiki ekstraksi MSI tanpa pemasangan: msiexec menerima parameter TARGETDIR dengan format yang salah (dengan spasi di jalur) dan menampilkan bantuan alih-alih bekerja

## v9.3

- Tab baru "Image ISO": membuat image ISO dengan label volume yang diperlukan (misalnya TRAOD1) dari folder berisi file disk. Untuk game lama yang meminta memasukkan disk: image dipasang dengan klik kanan "Mount" (Windows 10 dan 11), muncul sebagai drive DVD dengan label itu, dan game melihat "disk"
- Image dibuat tanpa program pihak ketiga (ISO 9660 dan Joliet: nama panjang dan Unicode, file hingga 4 GB)
- Diterjemahkan ke semua 34 bahasa

## v9.2

- Pintasan desktop: setelah pembuatan, Portabilizer menanyakan apakah akan membuat pintasan. Klik ganda padanya menjalankan program dari folder portabel
- Ikon pintasan diambil dari program itu sendiri; jika exe tidak memiliki ikon, digunakan .ico di dekatnya atau ikon dari autorun.inf milik disk
- Folder hasil berisi Create_Shortcut.bat: jika folder dipindahkan, jalankan file itu dan pintasan dibuat lagi. Tab "Riwayat" memiliki tombol "Pintasan desktop" untuk folder yang sudah dibuat
- Diperbaiki: jendela "Buka"/"Simpan" di program portabel tidak lagi menampilkan "Location is not available". Launch.bat kini membuat folder Desktop, Downloads, Music, Pictures, Videos, dan Saved Games di Data (sebelumnya folder itu tidak ada, padahal Windows membuka dialog tepat di sana). Untuk folder yang sudah dibuat, cukup buat ulang Launch.bat dengan mode "Hanya Launch.bat" atau buat folder tersebut di Data secara manual
- Diterjemahkan ke semua 34 bahasa

## v9.1

- Bahasa antarmuka: tab «Bahasa» (dengan ikon globe), seperti di pengaturan Windows: setiap bahasa ditampilkan dengan namanya sendiri dan di bawahnya nama dalam bahasa antarmuka. Jendela, petunjuk, log, dialog, dan riwayat sudah diterjemahkan. Saat bahasa diganti, jendela dimulai ulang; pengaturan Anda tetap tersimpan
- Bahasa: 34 (русский, English, Eesti, Français, Español, Deutsch, Italiano, Português, Nederlands, Polski, Українська, Svenska, Suomi, Türkçe, 中文, 日本語, 한국어, العربية, Čeština, Română, Magyar, Ελληνικά, עברית, हिन्दी, Indonesia, Tiếng Việt, ไทย, Български, Српски, Hrvatski, Latviešu, Lietuvių, Norsk, Dansk)
- Saat pertama dijalankan, bahasa Windows digunakan (jika termasuk yang diterjemahkan), jika tidak, bahasa Inggris
- File portabilizer.log masih ditulis dalam bahasa Rusia, sehingga lebih mudah menelusuri kesalahan

## v9.0

- Tidak perlu memasang pustaka: program melihat pustaka mana yang dibutuhkan game atau aplikasi dan menawarkan untuk menaruhnya di samping exe (file sudah tertanam di Portabilizer)
- DirectX: rilis June 2010 dan rilis lama 2005-2009 (d3dx9_24…43, d3dx10, XACT, XAudio, xinput) untuk game lama
- Visual C++ 2010, 2012, 2013 dan 2015-2022, OpenAL (bersama wrap_oal.dll)
- Set Cab yang tidak dapat dibaca sendiri oleh program tidak lagi dilewati: ekstraksi ditangani oleh expand.exe (Windows)
- Set pustaka dibuat dengan skrip tools/collect_redist.bat

## v8.9

- Mode R: exe biasa tidak lagi disalin, melainkan dipindahkan ke folder App. Pada satu drive ini instan dan tidak butuh ruang tambahan (sebelumnya selama proses dibutuhkan dua kali lipat ruang)
- Untuk arsip dan installer, Mode R tetap butuh ruang: keduanya diekstrak lebih dulu, baru kemudian sumbernya dihapus. Anda dapat mengekstrak ke drive lain lewat kolom «Tujuan»
- Petunjuk dan jendela konfirmasi Mode R telah diperbarui
- Ikon pena piksel (biru untuk versi biasa, merah untuk R) dengan tema «Klasik (sistem)»; tema lain tetap memakai ikon halus

## v8.8

- Pemeriksaan pembaruan: program memeriksa GitHub Releases sendiri dan memberi tahu saat versi baru terbit (dapat dimatikan dengan kotak centang di tab «Versi»)
- Bekerja lebih baik dengan Portabilizer Launcher: versi dalam daftar, deskripsi «yang baru», pemasangan sekali klik

## v8.7

- Tema: terang, gelap, tema merah untuk Mode R, pilih warna sendiri
- Pencarian otomatis 7-Zip yang terpasang
- Pustaka DirectX di dalam program (muncul dialog jika game tidak memilikinya)
- Peluncuran tanpa permintaan UAC untuk program yang meminta hak administrator
- Menghapus petunjuk memori yang ganda
