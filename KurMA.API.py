from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional, Dict

# Inisialisasi aplikasi FastAPI
app = FastAPI(
    title="API Kurikulum Merdeka - Fase Bahasa Inggris",
    description="API ini menyediakan data lengkap mengenai Capaian Pembelajaran (CP) dan Alur Tujuan Pembelajaran (ATP) untuk mata pelajaran Bahasa Inggris dalam Kurikulum Merdeka.",
    version="1.0.0",
)

# --- Model Pydantic untuk Struktur Data ---

class Keterampilan(BaseModel):
    menyimak_berbicara: str
    membaca_memirsa: str
    menulis_mempresentasikan: str

class ATPKemendikbud(BaseModel):
    penyusun: str
    alur_tujuan_pembelajaran: List[str]

class TujuanPembelajaranModifikasi(BaseModel):
    tujuan_pembelajaran: str
    aktivitas_aplikatif: str
    dimensi_profil_pelajar_pancasila: List[str]

class ATPModifikasi(BaseModel):
    fokus: str
    tujuan_pembelajaran: List[TujuanPembelajaranModifikasi]

class Fase(BaseModel):
    fase: str
    deskripsi_umum: str
    kelas: str
    deskripsi_keterampilan: Keterampilan
    atp_kemendikbud: Optional[ATPKemendikbud] = None
    atp_modifikasi: Optional[ATPModifikasi] = None

# --- Database (Hardcoded dari Dokumen) ---

db: Dict[str, Fase] = {
    "A": Fase(
        fase="A",
        kelas="Umumnya Kelas 1-2 SD",
        deskripsi_umum="Pada akhir Fase A, peserta didik menggunakan bahasa Inggris untuk berinteraksi dalam lingkup sosial dan situasi kelas yang dapat diprediksi. Interaksi ini terbatas pada topik-topik yang sangat dikenal seperti diri sendiri dan lingkungan terdekat. Mereka memahami instruksi-instruksi sederhana yang sering digunakan di kelas dan merespons teks-teks pendek yang dibacakan atau gambar-gambar yang sudah dikenal. Kemampuan mereka untuk menulis masih sangat terbatas pada menyalin kata-kata yang sudah dikenal.",
        deskripsi_keterampilan=Keterampilan(
            menyimak_berbicara="Peserta didik menggunakan bahasa Inggris sederhana untuk berinteraksi dalam situasi sosial sehari-hari yang dapat diprediksi, seperti berkenalan, memberikan informasi diri, mengucapkan salam dan selamat tinggal. Mereka merespon instruksi-instruksi sederhana, baik terkait mata pelajaran maupun tidak, dengan gerakan tubuh atau menjawab pertanyaan dengan kata-kata tunggal atau frasa sederhana. Mereka memahami ide pokok dari informasi yang disampaikan secara lisan dengan bantuan visual dan menggunakan kosakata yang sudah dikenal.",
            membaca_memirsa="Peserta didik merespon secara lisan dan dengan gerakan tubuh terhadap teks-teks pendek dan sederhana dalam bahasa Inggris yang dibacakan guru. Mereka menunjukan pemahaman mereka atas teks atau gambar yang diperlihatkan dengan komunikasi non-verbal.",
            menulis_mempresentasikan="Keterampilan menulis peserta didik di fase ini terbatas pada menyalin dan menebalkan kata-kata dan frasa dalam bahasa Inggris."
        ),
        atp_kemendikbud=ATPKemendikbud(
            penyusun="Ilmiati Ikhtiari Susamsa dan Dolly Silviana",
            alur_tujuan_pembelajaran=[
                "Memahami terhadap kata, instruksi, atau pertanyaan yang diberikan melalui respons verbal atau non verbal dengan alat bantu visual.",
                "Memahami ide pokok dari informasi yang disampaikan secara lisan untuk berinteraksi dalam situasi sosial atau kelas secara verbal atau non verbal.",
                "Menanggapi instruksi, informasi, atau pertanyaan sederhana untuk berinteraksi dalam situasi sosial atau kelas menggunakan alat bantu visual secara verbal atau non verbal.",
                "Mengetahui makna kata, frasa, atau instruksi sederhana yang dibacakan.",
                "Memproduksi kata, frasa, atau instruksi sederhana secara verbal atau non verbal untuk berinteraksi dalam situasi sosial atau kelas menggunakan alat bantu visual.",
                "Memahami teks visual sederhana dan familiar yang dibacakan atau diperdengarkan.",
                "Menanggapi teks visual sederhana yang dibacakan untuk menunjukan pemahaman terhadap teks sederhana atau gambar/ilustrasi yang diperlihatkan."
            ]
        ),
        atp_modifikasi=ATPModifikasi(
            fokus="Belajar Melalui Bermain dan Interaksi. Fokus pada pengenalan bahasa Inggris sebagai alat komunikasi yang menyenangkan melalui aktivitas fisik, lagu, dan permainan.",
            tujuan_pembelajaran=[
                TujuanPembelajaranModifikasi(
                    tujuan_pembelajaran="Merespons instruksi verbal sangat sederhana (contoh: stand up, listen, point to...) menggunakan gerakan tubuh dalam konteks permainan di kelas.",
                    aktivitas_aplikatif="Bermain \"Simon Says\". Menyanyikan lagu dengan gerakan seperti \"Head, Shoulders, Knees, and Toes\".",
                    dimensi_profil_pelajar_pancasila=["Mandiri: Berani mencoba dan mengikuti instruksi."]
                ),
                TujuanPembelajaranModifikasi(
                    tujuan_pembelajaran="Mengidentifikasi dan menyebutkan nama benda, warna, dan angka yang sering dijumpai di lingkungan kelas dan rumah dengan bantuan visual.",
                    aktivitas_aplikatif="Membuat kolase gambar benda-benda di kelas. Bermain tebak warna (\"What color is it?\"). Menghitung mainan bersama.",
                    dimensi_profil_pelajar_pancasila=["Kreatif: Menghasilkan karya sederhana (kolase)."]
                ),
                TujuanPembelajaranModifikasi(
                    tujuan_pembelajaran="Mengajukan dan menjawab pertanyaan sangat sederhana (\"What is your name?\", \"How are you?\") dalam interaksi sosial dengan teman dan guru.",
                    aktivitas_aplikatif="Sesi perkenalan singkat di awal pelajaran. Bermain peran sebagai tamu dan tuan rumah dalam permainan sederhana.",
                    dimensi_profil_pelajar_pancasila=["Bergotong Royong: Membangun interaksi positif dengan teman."]
                ),
                TujuanPembelajaranModifikasi(
                    tujuan_pembelajaran="Menunjukkan pemahaman terhadap cerita pendek yang dibacakan guru dengan menunjuk gambar atau menirukan suara.",
                    aktivitas_aplikatif="Sesi storytelling menggunakan buku cerita bergambar besar (big book). Siswa diminta menunjuk karakter atau objek yang disebutkan.",
                    dimensi_profil_pelajar_pancasila=["Bernalar Kritis: Menghubungkan kata yang didengar dengan gambar."]
                )
            ]
        )
    ),
    "B": Fase(
        fase="B",
        kelas="Umumnya Kelas 3-4 SD",
        deskripsi_umum="Pada akhir Fase B, peserta didik memahami dan mengomunikasikan ide dan pengalaman mereka menggunakan kalimat-kalimat berpola dalam lingkup sosial dan kelas yang dapat diprediksi. Mereka menggunakan bahasa Inggris sederhana untuk berinteraksi dengan orang lain tentang topik-topik yang sudah dikenal dalam kehidupan sehari-hari dan di kelas. Mereka memahami kata-kata dan frasa yang sering digunakan dan teks-teks pendek dan sederhana dengan bantuan visual. Mereka mulai menghasilkan teks-teks pendek dan sederhana dengan bantuan guru.",
        deskripsi_keterampilan=Keterampilan(
            menyimak_berbicara="Peserta didik menggunakan kalimat-kalimat dengan pola tertentu untuk berinteraksi dalam lingkup sosial dan kelas yang dapat diprediksi. Mereka dapat mengungkapkan perasaan, menyampaikan kebutuhan dasar, dan meminta pertolongan. Mereka dapat menjawab pertanyaan sederhana dan mengikuti serangkaian instruksi sederhana. Mereka dapat memahami ide pokok dan informasi spesifik dalam percakapan yang dapat diprediksi dan teks lisan dengan topik-topik yang sudah dikenal.",
            membaca_memirsa="Peserta didik memahami kata-kata yang sering digunakan sehari-hari dengan bantuan gambar/ilustrasi. Mereka membaca dan memberikan respons terhadap berbagai macam teks pendek dan sederhana dalam bentuk tulisan atau digital, termasuk teks visual, multimodal atau interaktif. Mereka menemukan informasi spesifik dalam sebuah teks.",
            menulis_mempresentasikan="Peserta didik mengomunikasikan ide dan pengalaman mereka melalui salinan tulisan dan tulisan sederhana. Mereka menghasilkan teks deskriptif dan prosedur sederhana menggunakan kata/frasa dan gambar. Mereka menulis kosakata yang berkaitan dengan lingkungan kelas dan rumah dalam bahasa Inggris menggunakan ejaan yang digunakan dalam bahasa Inggris."
        ),
        atp_kemendikbud=ATPKemendikbud(
            penyusun="Maylen L. Kalangi, Viena Paramitha Antaresty, Ellena Brilian, Sigit Wiyono, Elizabeth Bunga Dwi Untari, I Gusti Agung Yulia Kurmala Dewi",
            alur_tujuan_pembelajaran=[
                "Memahami kata, frasa, kalimat, dan teks sederhana yang sering digunakan sehari-hari dengan bantuan gambar/ilustrasi dan menggunakannya dengan pola tertentu untuk berinteraksi pada situasi sosial di dalam dan di luar kelas yang dapat diprediksi.",
                "Memahami kata-kata, frasa, kalimat, atau teks sederhana yang berhubungan dengan benda-benda konkret di sekitar kelas dan mengomunikasikannya secara lisan, visual, dan salinan tulisan.",
                "Memahami ide pokok dari informasi yang disampaikan dan memberikan respon baik secara verbal maupun non verbal terhadap teks pendek sederhana melalui gambar dan salinan tulisan."
            ]
        ),
        atp_modifikasi=ATPModifikasi(
            fokus="Komunikasi Kontekstual Sederhana. Fokus pada penggunaan bahasa Inggris untuk mendeskripsikan diri dan lingkungan terdekat dalam kalimat sederhana.",
            tujuan_pembelajaran=[
                TujuanPembelajaranModifikasi(
                    tujuan_pembelajaran="Mendeskripsikan anggota keluarga dan hewan peliharaan menggunakan frasa dan kalimat sederhana secara lisan dengan bantuan gambar atau foto.",
                    aktivitas_aplikatif="Proyek \"My Family Tree\": Siswa membawa foto keluarga, lalu menceritakan anggota keluarganya di depan kelas secara singkat.",
                    dimensi_profil_pelajar_pancasila=["Mandiri: Berani mempresentasikan hasil karya pribadi."]
                ),
                TujuanPembelajaranModifikasi(
                    tujuan_pembelajaran="Memberi dan meminta informasi tentang benda-benda di dalam tas sekolah (school supplies) melalui dialog pendek dan terstruktur.",
                    aktivitas_aplikatif="Bermain peran jual-beli di \"toko peralatan sekolah\". Siswa berpasangan untuk menanyakan harga atau ketersediaan barang.",
                    dimensi_profil_pelajar_pancasila=["Bergotong Royong: Bekerja sama dalam dialog berpasangan."]
                ),
                TujuanPembelajaranModifikasi(
                    tujuan_pembelajaran="Memahami dan mengikuti instruksi sederhana yang terdiri dari beberapa langkah (contoh: take your book, open page 5, and draw a cat).",
                    aktivitas_aplikatif="Membuat sebuah karya seni atau kerajinan tangan sederhana (origami) dengan mengikuti instruksi visual dan lisan dari guru.",
                    dimensi_profil_pelajar_pancasila=["Bernalar Kritis: Memproses dan melaksanakan instruksi berurutan."]
                ),
                TujuanPembelajaranModifikasi(
                    tujuan_pembelajaran="Menulis kalimat sederhana untuk memberi label pada gambar atau mendeskripsikan sebuah adegan dalam gambar.",
                    aktivitas_aplikatif="Kegiatan \"Gallery Walk\": Siswa melihat beberapa gambar, lalu menulis satu kalimat deskriptif tentang setiap gambar di kertas catatan.",
                    dimensi_profil_pelajar_pancasila=["Kreatif: Mengembangkan ide dari stimulus visual menjadi tulisan."]
                )
            ]
        )
    ),
    "C": Fase(
        fase="C",
        kelas="Umumnya Kelas 5-6 SD",
        deskripsi_umum="Pada akhir Fase C, peserta didik menggunakan teks lisan, tulisan dan visual dalam bahasa Inggris untuk berinteraksi dan berkomunikasi dalam konteks yang lebih beragam dan dalam situasi formal dan informal. Peserta didik dapat menggunakan berbagai jenis teks seperti narasi, deskripsi, prosedur, dan teks khusus (pesan singkat, iklan) untuk berkomunikasi dan memaparkan informasi. Mereka diharapkan dapat membuat tulisan sederhana dan menyampaikan ide serta pengalaman mereka. Mereka juga diharapkan mulai dapat mengekspresikan minat pribadi mereka.",
        deskripsi_keterampilan=Keterampilan(
            menyimak_berbicara="Peserta didik berinteraksi dengan orang lain menggunakan kalimat-kalimat berpola dalam lingkup sosial dan kelas yang dapat diprediksi. Mereka dapat membuat pertanyaan-pertanyaan sederhana, meminta klarifikasi, dan meminta izin. Mereka dapat memahami ide pokok dan detail yang relevan dalam diskusi, percakapan, dan presentasi lisan dalam konteks kehidupan sekolah dan di rumah dengan topik-topik yang sudah dikenal.",
            membaca_memirsa="Peserta didik membaca dan memberikan respons terhadap berbagai macam teks pendek dan sederhana, dalam bentuk tulisan maupun digital, termasuk teks visual, multimodal atau interaktif. Mereka menemukan informasi spesifik dan membuat kesimpulan sederhana mengenai teks-teks tersebut. Untuk memahami teks, mereka dapat menggunakan pengetahuan yang dimiliki mengenai topik dan petunjuk visual.",
            menulis_mempresentasikan="Peserta didik mengomunikasikan ide dan pengalaman mereka melalui paragraf sederhana dan terstruktur, menunjukkan perkembangan dalam penggunaan kosakata dan struktur kalimat sederhana. Dengan bantuan guru, mereka menghasilkan berbagai macam teks tulisan dan visual, fiksi maupun non-fiksi, dengan topik yang beragam. Mereka menghasilkan teks deskripsi, prosedur, dan recount sederhana serta mengembangkan ide-ide untuk membuat tulisan dengan menunjukkan pemahaman dasar mengenai proses menulis."
        ),
        atp_kemendikbud=None, # Data tidak tersedia di dokumen
        atp_modifikasi=ATPModifikasi(
            fokus="Menjelajah Teks dan Ide. Fokus pada pemahaman dan produksi teks pendek dan sederhana untuk berbagai tujuan, seperti menceritakan pengalaman dan memberi petunjuk.",
            tujuan_pembelajaran=[
                TujuanPembelajaranModifikasi(
                    tujuan_pembelajaran="Menceritakan kembali sebuah peristiwa atau pengalaman pribadi (contoh: kegiatan di hari libur) dalam 2-3 kalimat sederhana secara lisan dan tulisan.",
                    aktivitas_aplikatif="Membuat mini-scrapbook atau komik strip tentang \"My Last Holiday\". Siswa menulis keterangan singkat untuk setiap gambar.",
                    dimensi_profil_pelajar_pancasila=["Kreatif: Mengubah pengalaman menjadi bentuk cerita visual dan tulisan."]
                ),
                TujuanPembelajaranModifikasi(
                    tujuan_pembelajaran="Membaca teks deskriptif pendek untuk menemukan informasi spesifik tentang orang, tempat, atau benda.",
                    aktivitas_aplikatif="Diberikan sebuah teks deskripsi tentang hewan. Siswa diminta mengisi tabel informasi (nama hewan, makanan, habitat, ciri khas).",
                    dimensi_profil_pelajar_pancasila=["Bernalar Kritis: Memilah dan menemukan informasi relevan dalam teks."]
                ),
                TujuanPembelajaranModifikasi(
                    tujuan_pembelajaran="Menulis dan mempresentasikan serangkaian instruksi sederhana untuk melakukan sesuatu (contoh: cara membuat teh, cara bermain permainan tradisional).",
                    aktivitas_aplikatif="Proyek \"How-To Video\": Siswa secara berkelompok membuat video tutorial singkat tentang aktivitas yang mereka kuasai.",
                    dimensi_profil_pelajar_pancasila=["Bergotong Royong", "Kreatif: Berkolaborasi untuk merancang dan memproduksi konten."]
                ),
                TujuanPembelajaranModifikasi(
                    tujuan_pembelajaran="Menyampaikan pendapat sederhana (I like... because..., I don't like... because...) tentang sebuah cerita atau film pendek yang ditonton.",
                    aktivitas_aplikatif="Setelah menonton film animasi pendek, siswa menulis ulasan singkat atau berbagi pendapat dalam diskusi kelompok kecil.",
                    dimensi_profil_pelajar_pancasila=["Bernalar Kritis: Memberikan alasan logis untuk mendukung pendapat."]
                )
            ]
        )
    ),
    "D": Fase(
        fase="D",
        kelas="Umumnya Kelas 7-9 SMP",
        deskripsi_umum="Pada akhir Fase D, peserta didik menggunakan teks lisan, tulisan dan visual dalam bahasa Inggris untuk berinteraksi dan berkomunikasi dalam konteks yang lebih beragam dan dalam situasi formal dan informal. Peserta didik dapat menggunakan berbagai jenis teks seperti narasi, deskripsi, prosedur, teks khusus (pesan singkat, iklan) dan teks otentik untuk berkomunikasi. Mereka dapat memahami dan menyampaikan ide dari berbagai macam topik dan sumber. Peserta didik juga dapat mengekspresikan tanggapan mereka terhadap berbagai macam teks.",
        deskripsi_keterampilan=Keterampilan(
            menyimak_berbicara="Peserta didik menggunakan bahasa Inggris untuk berinteraksi dan saling bertukar ide, pengalaman, minat, pendapat dan pandangan dengan guru, teman sebaya dan orang lain dalam berbagai macam konteks familiar yang formal maupun informal. Dengan pengulangan dan pergantian kosakata, mereka memahami ide utama dan detail yang relevan dari diskusi atau presentasi mengenai topik yang dekat dengan kehidupan pemuda. Mereka memberikan pendapat, membuat perbandingan dan menyampaikan preferensi. Mereka menjelaskan dan memperjelas jawaban mereka menggunakan struktur kalimat dan kata kerja sederhana.",
            membaca_memirsa="Peserta didik membaca dan merespon teks familiar dan tidak familiar yang mengandung struktur yang telah dipelajari dan kosakata yang familiar secara mandiri. Mereka mencari dan mengevaluasi ide utama dan informasi spesifik dalam berbagai jenis teks. Teks ini dapat berbentuk cetak atau digital, termasuk diantaranya teks visual, multimodal atau interaktif. Mereka mengidentifikasi tujuan teks dan mulai melakukan inferensi untuk memahami informasi tersirat dalam sebuah teks.",
            menulis_mempresentasikan="Peserta didik mengomunikasikan ide dan pengalaman mereka melalui paragraf sederhana dan terstruktur, menunjukkan perkembangan dalam penggunaan kosakata spesifik dan struktur kalimat sederhana. Menggunakan contoh, mereka membuat perencanaan, menulis, dan menyajikan teks informasi, imajinasi dan persuasi dengan menggunakan kalimat sederhana dan majemuk untuk menyusun argumen dan penjelasan."
        ),
        atp_kemendikbud=ATPKemendikbud(
            penyusun="Aji Jehan Fellani, Efidwisma, Rezki Intan, Ridha Wulantika Rosman, Amanah, Riska Nur Asyiah",
            alur_tujuan_pembelajaran=[
                "Peserta didik dapat menggunakan Bahasa Inggris untuk memproduksi teks deskriptif lisan, tulisan, dan visual.",
                "Peserta didik dapat menggunakan Bahasa Inggris untuk memproduksi teks prosedur lisan, tulisan, dan visual.",
                "Peserta didik dapat menggunakan bahasa Inggris untuk memproduksi teks recount lisan, tulisan, dan visual.",
                "Peserta didik dapat menggunakan bahasa Inggris untuk memproduksi teks naratif lisan, tulisan, dan visual."
            ]
        ),
        atp_modifikasi=ATPModifikasi(
            fokus="Komunikasi Fungsional dan Kreatif. Fokus pada penggunaan berbagai jenis teks untuk berinteraksi, berbagi informasi, dan mengekspresikan ide dalam konteks yang lebih luas.",
            tujuan_pembelajaran=[
                TujuanPembelajaranModifikasi(
                    tujuan_pembelajaran="Menganalisis dan menyajikan informasi dari teks prosedur untuk menciptakan sebuah produk atau memecahkan masalah.",
                    aktivitas_aplikatif="Proyek \"Upcycle Project\": Siswa mencari teks prosedur cara mendaur ulang barang bekas, lalu membuat produk baru dan mempresentasikannya.",
                    dimensi_profil_pelajar_pancasila=["Kreatif", "Gotong Royong: Menciptakan solusi dari barang bekas secara kolaboratif."]
                ),
                TujuanPembelajaranModifikasi(
                    tujuan_pembelajaran="Membandingkan dan mendeskripsikan dua tempat atau objek pilihan dalam bentuk tulisan (blog post) atau presentasi lisan (podcast) dengan struktur yang jelas.",
                    aktivitas_aplikatif="Proyek \"Local vs. Global\": Siswa membandingkan makanan lokal dengan makanan internasional, atau tempat wisata lokal dengan tempat wisata terkenal di dunia.",
                    dimensi_profil_pelajar_pancasila=["Berkebinekaan Global", "Bernalar Kritis: Menganalisis persamaan dan perbedaan antar budaya."]
                ),
                TujuanPembelajaranModifikasi(
                    tujuan_pembelajaran="Mengembangkan sebuah cerita naratif (pengalaman pribadi atau fiksi) dengan alur sederhana (awal, tengah, akhir) dan mempresentasikannya dalam format digital (misalnya, comic strip digital atau storyboard).",
                    aktivitas_aplikatif="Siswa membuat cerita pengalaman lucu atau menakutkan, lalu mengubahnya menjadi cerita bergambar menggunakan aplikasi digital.",
                    dimensi_profil_pelajar_pancasila=["Kreatif: Menggunakan teknologi untuk bercerita."]
                ),
                TujuanPembelajaranModifikasi(
                    tujuan_pembelajaran="Berpartisipasi dalam diskusi untuk menyampaikan dan menanggapi pendapat tentang isu yang relevan dengan kehidupan remaja (contoh: penggunaan media sosial, hobi).",
                    aktivitas_aplikatif="Sesi debat terstruktur tentang topik seperti \"Is online gaming good or bad for students?\".",
                    dimensi_profil_pelajar_pancasila=["Bernalar Kritis", "Bergotong Royong: Membangun argumen dan mendengarkan perspektif orang lain."]
                )
            ]
        )
    ),
    "E": Fase(
        fase="E",
        kelas="Umumnya Kelas 10 SMA",
        deskripsi_umum="Pada akhir Fase E, peserta didik menggunakan teks lisan, tulisan dan visual dalam bahasa Inggris untuk berkomunikasi sesuai dengan situasi, tujuan, dan pemirsa/pembacanya. Berbagai jenis teks seperti narasi, deskripsi, prosedur, eksposisi, recount, dan report menjadi rujukan utama dalam menggunakan bahasa Inggris di fase ini. Peserta didik menggunakan bahasa Inggris untuk berdiskusi dan menyampaikan keinginan/perasaan. Mereka dapat memahami dan mempresentasikan pandangan/pendapat, dan membuat perbandingan. Mereka juga dapat menyajikan dan mengevaluasi informasi serta membuat kesimpulan sederhana.",
        deskripsi_keterampilan=Keterampilan(
            menyimak_berbicara="Peserta didik menggunakan bahasa Inggris untuk berkomunikasi dengan guru, teman sebaya dan orang lain dalam berbagai macam situasi dan tujuan. Mereka menggunakan dan merespon pertanyaan terbuka dan menggunakan strategi untuk memulai, mempertahankan dan menyimpulkan percakapan dan diskusi. Mereka memahami dan mengidentifikasi ide utama dan detail relevan dari diskusi atau presentasi mengenai topik yang dekat dengan kehidupan pemuda. Mereka menggunakan bahasa Inggris untuk menyampaikan opini terhadap isu yang dekat dengan kehidupan pemuda dan untuk membahas minat.",
            membaca_memirsa="Peserta didik membaca dan merespon berbagai macam teks seperti narasi, deskripsi, prosedur, eksposisi, recount, dan report. Mereka membaca untuk mempelajari sesuatu atau untuk mendapatkan informasi. Mereka mencari dan mengevaluasi detail spesifik dan ide utama dari berbagai macam jenis teks. Teks ini dapat berbentuk cetak atau digital, termasuk di antaranya teks visual, multimodal atau interaktif. Pemahaman mereka terhadap ide pokok, isu-isu atau pengembangan plot dalam berbagai macam teks mulai berkembang.",
            menulis_mempresentasikan="Peserta didik menulis berbagai jenis teks fiksi dan non-fiksi, melalui aktivitas yang dipandu, menunjukkan kesadaran peserta didik terhadap tujuan dan target pembaca. Mereka membuat perencanaan, menulis, mengulas dan menulis ulang berbagai jenis tipe teks dengan menunjukkan strategi koreksi diri, termasuk tanda baca dan huruf besar. Mereka menyampaikan ide menggunakan kosakata dan kata kerja umum dalam tulisannya. Mereka menyajikan informasi menggunakan berbagai mode presentasi untuk menyesuaikan dengan pemirsa dan untuk mencapai tujuan yang berbeda-beda, dalam bentuk cetak dan digital."
        ),
        atp_kemendikbud=ATPKemendikbud(
            penyusun="Adhi Sulandani Pangreksa, Cucu Rukmini, Dwi Haryanti, Eva Djuliawati, Ikhsan Cahyana, Neneng Hendriyani, M.Pd",
            alur_tujuan_pembelajaran=[
                "Menggunakan bahasa Inggris untuk memproduksi teks deskripsi lisan, tulisan, dan visual.",
                "Menggunakan bahasa Inggris untuk menghasilkan teks recount lisan, tulisan, dan visual.",
                "Memproduksi teks prosedur lisan dan teks prosedur tulis sesuai tujuan, langkah-langkah penulisan dan unsur kebahasaan.",
                "Menggunakan bahasa Inggris untuk menghasilkan teks eksposisi lisan, tulisan, dan visual.",
                "Memproduksi teks naratif sesuai dengan konteks dan tujuan yang hendak dicapai."
            ]
        ),
        atp_modifikasi=ATPModifikasi(
            fokus="Argumen dan Analisis Kritis. Fokus pada penggunaan bahasa Inggris untuk menganalisis informasi, membangun argumen, dan meyakinkan audiens dalam konteks akademik dan sosial.",
            tujuan_pembelajaran=[
                TujuanPembelajaranModifikasi(
                    tujuan_pembelajaran="Menganalisis isu aktual dari berbagai sumber (artikel berita, video) untuk mengidentifikasi argumen utama dan bukti pendukung.",
                    aktivitas_aplikatif="Studi kasus tentang isu lingkungan (contoh: sampah plastik). Siswa membaca artikel dan menonton video, lalu memetakan argumen pro dan kontra.",
                    dimensi_profil_pelajar_pancasila=["Bernalar Kritis: Mengevaluasi validitas informasi dan argumen dari berbagai sumber."]
                ),
                TujuanPembelajaranModifikasi(
                    tujuan_pembelajaran="Menulis teks eksposisi (contoh: esai, surat kepada editor) untuk meyakinkan pembaca tentang suatu sudut pandang dengan menyajikan argumen logis dan bukti relevan.",
                    aktivitas_aplikatif="Proyek kampanye sosial: Siswa memilih satu isu di sekolah (contoh: kebersihan, perundungan) dan menulis teks persuasif untuk dipajang di mading sekolah.",
                    dimensi_profil_pelajar_pancasila=["Mandiri", "Kreatif: Mengambil inisiatif untuk menyuarakan perubahan positif."]
                ),
                TujuanPembelajaranModifikasi(
                    tujuan_pembelajaran="Menyajikan laporan lisan (presentasi) hasil pengamatan atau riset sederhana (contoh: survei tentang kebiasaan membaca teman sekelas) secara terstruktur.",
                    aktivitas_aplikatif="Siswa melakukan survei kecil di kelas, menganalisis data dalam bentuk grafik sederhana, dan melaporkan temuannya di depan kelas.",
                    dimensi_profil_pelajar_pancasila=["Gotong Royong", "Bernalar Kritis: Bekerja sama mengumpulkan data dan menyajikannya secara sistematis."]
                ),
                TujuanPembelajaranModifikasi(
                    tujuan_pembelajaran="Mengevaluasi dan memberikan ulasan (review) terhadap sebuah karya (film, buku, lagu) dengan kriteria yang jelas dan argumen yang mendukung.",
                    aktivitas_aplikatif="Menulis ulasan film untuk blog kelas atau membuat video ulasan singkat untuk diunggah ke media sosial sekolah.",
                    dimensi_profil_pelajar_pancasila=["Kreatif", "Bernalar Kritis: Menerapkan kriteria penilaian dan mengomunikasikan evaluasi secara efektif."]
                )
            ]
        )
    ),
    "F": Fase(
        fase="F",
        kelas="Umumnya Kelas 11-12 SMA",
        deskripsi_umum="Pada akhir Fase F, peserta didik menggunakan teks lisan, tulisan dan visual dalam bahasa Inggris untuk berkomunikasi sesuai dengan situasi, tujuan, dan pemirsa/pembacanya. Berbagai jenis teks seperti narasi, deskripsi, prosedur, eksposisi, recount, dan report menjadi rujukan utama dalam menggunakan bahasa Inggris di fase ini. Peserta didik menggunakan bahasa Inggris untuk berdiskusi, menyampaikan keinginan/perasaan, menyajikan dan mengevaluasi informasi, serta membahas gagasan. Mereka menggunakan kemampuan berbahasa Inggris untuk mengeksplorasi berbagai macam teks dalam lingkup minat remaja dan isu-isu yang relevan secara global.",
        deskripsi_keterampilan=Keterampilan(
            menyimak_berbicara="Peserta didik menggunakan bahasa Inggris untuk berkomunikasi dengan guru, teman sebaya dan orang lain dalam berbagai macam situasi dan tujuan. Mereka menggunakan, merespon pertanyaan dan menggunakan strategi untuk memulai, mempertahankan dan menyimpulkan percakapan dan diskusi. Mereka memahami dan mengidentifikasi ide utama dan detail relevan dari diskusi atau presentasi mengenai berbagai macam topik. Mereka menggunakan bahasa Inggris untuk menyampaikan opini terhadap isu sosial dan untuk membahas minat.",
            membaca_memirsa="Peserta didik membaca dan merespon secara mandiri berbagai macam teks seperti narasi, deskripsi, prosedur, eksposisi, recount, dan report. Mereka membaca untuk mempelajari sesuatu dari berbagai sumber atau untuk hiburan. Mereka mencari, membuat sintesis dan mengevaluasi detail spesifik dan ide utama dari berbagai macam jenis teks. Teks ini dapat berbentuk cetak atau digital, termasuk di antaranya teks visual, multimodal atau interaktif. Mereka menunjukkan pemahaman terhadap ide pokok, isu-isu atau pengembangan plot dalam berbagai macam teks.",
            menulis_mempresentasikan="Peserta didik menulis berbagai jenis teks fiksi dan faktual secara mandiri, menunjukkan kesadaran peserta didik terhadap tujuan dan target pembaca. Mereka membuat perencanaan, menulis, mengulas dan menulis ulang berbagai jenis tipe teks dengan menunjukkan strategi koreksi diri, termasuk tanda baca, huruf besar dan tata bahasa. Mereka menyampaikan ide kompleks dan menggunakan berbagai kosakata dan tata bahasa yang beragam dalam tulisannya. Mereka menyajikan informasi menggunakan berbagai mode presentasi untuk menyesuaikan dengan pemirsa dan untuk mencapai tujuan yang berbeda-beda, dalam bentuk cetak dan digital."
        ),
        atp_kemendikbud=None, # Data tidak tersedia di dokumen
        atp_modifikasi=None  # Data tidak tersedia di dokumen
    )
}

# --- Endpoint API ---

@app.get("/", tags=["Home"])
def read_root():
    """
    Endpoint utama yang memberikan pesan selamat datang.
    """
    return {"message": "Selamat datang di API Fase CP dan ATP Kurikulum Merdeka Bahasa Inggris"}

@app.get("/fase", response_model=List[str], tags=["Fase"])
def get_all_fase_ids():
    """
    Mengembalikan daftar semua ID Fase yang tersedia (A, B, C, D, E, F).
    """
    return list(db.keys())

@app.get("/fase/{fase_id}", response_model=Fase, tags=["Fase"])
def get_fase_detail(fase_id: str):
    """
    Mengambil data detail untuk sebuah Fase berdasarkan ID-nya.

    - **fase_id**: ID dari fase yang ingin diakses (contoh: A, B, C).
    """
    fase_data = db.get(fase_id.upper())
    if not fase_data:
        raise HTTPException(status_code=404, detail=f"Fase dengan ID '{fase_id}' tidak ditemukan.")
    return fase_data