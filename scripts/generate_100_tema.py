#!/usr/bin/env python3
"""
Generate 00_tema/kalender_100_tema.csv with 100 Nusantara culinary themes,
interleaved across 5 categories (20 themes each), starting today (WIB / UTC+7).
"""

import csv
from datetime import datetime, timedelta, timezone
from pathlib import Path

WIB = timezone(timedelta(hours=7))

CATEGORIES = [
    "Fakta Bumbu",
    "Sejarah Makanan",
    "Minuman Tradisional",
    "Resep & Rahasia Dapur",
    "Sejarah & Ekonomi Kuliner",
]

THEMES_BY_CATEGORY = {
    "Fakta Bumbu": [
        ("Cabai Bukan Asli Nusantara", "cabai-bukan-asli-nusantara", "Cabai", "Sebelum abad ke-16 orang Nusantara memakai lada dan cabai jawa—bagaimana cabai Amerika menaklukkan lidah kita?"),
        ("Bawang Merah: Tulang Punggung Tumisan", "bawang-merah-tulang-punggung-tumisan", "Bawang Merah", "Mengapa hampir semua masakan Nusantara dimulai dengan menumis bawang merah hingga harum?"),
        ("Cengkeh: Emas Hitam dari Maluku", "cengkeh-emas-hitam-maluku", "Cengkeh", "Satu pohon cengkeh dulu bisa memicu perang antarbangsa Eropa di Kepulauan Maluku."),
        ("Pala: Biji Beracun yang Jadi Rebutan Dunia", "pala-biji-beracun-rebutan-dunia", "Pala", "Bagaimana biji pala dari Pulau Banda pernah lebih mahal daripada emas di pasar London?"),
        ("Lada: Raja Rempah Sebelum Cabai", "lada-raja-rempah-sebelum-cabai", "Lada", "Rasa pedas Nusantara dulunya bukan dari cabai, melainkan dari lada hitam dan putih."),
        ("Kayu Manis Kerinci: Manis dari Bukit Barisan", "kayu-manis-kerinci", "Kayu Manis", "Kulit pohon cassia dari Kerinci diam-diam menjadi komoditas ekspor utama dunia."),
        ("Kemiri: Pengental Alami Pengganti Krim", "kemiri-pengental-alami", "Kemiri", "Tanpa susu atau krim, kemiri membuat kuah opor dan soto jadi gurih dan kental."),
        ("Jahe: Penghangat dari Asia Tenggara", "jahe-penghangat-asia-tenggara", "Jahe", "Bagaimana rimpang jahe menyebar dari Nusantara hingga ke meja makan bangsawan Romawi?"),
        ("Kunyit: Pewarna Emas dan Pengawet Alami", "kunyit-pewarna-emas-pengawet", "Kunyit", "Bukan cuma bikin nasi kuning cantik, kunyit juga menjaga makanan awet di iklim tropis."),
        ("Terasi: Umami Fermentasi Pesisir", "terasi-umami-fermentasi-pesisir", "Terasi", "Aromanya menyengat, tapi kenapa sejumput terasi bisa mengubah sambal jadi luar biasa?"),
        ("Lengkuas: Aromatik Keras Penyeimbang Kuah", "lengkuas-aromatik-penyeimbang-kuah", "Lengkuas", "Sering tertukar dengan jahe, padahal lengkuas punya tugas khusus di rendang dan sayur asem."),
        ("Serai: Rumput Wangi Pengusir Bau Amis", "serai-rumput-wangi-pengusir-amis", "Serai", "Mengapa batang serai selalu digeprek sebelum masuk ke wajan?"),
        ("Daun Jeruk Purut: Segar yang Tak Tergantikan", "daun-jeruk-purut-segar", "Daun Jeruk Purut", "Sobek sedikit daun jeruk purut, dan aroma soto atau rendang langsung naik kelas."),
        ("Daun Salam: Rahasia Aroma Masakan Jawa", "daun-salam-rahasia-masakan-jawa", "Daun Salam", "Berbeda dengan bay leaf Barat, daun salam Indonesia punya wangi khas yang lembut."),
        ("Asam Jawa: Rasa Segar dari Buah Polong", "asam-jawa-rasa-segar", "Asam Jawa", "Meski bernama Asam Jawa, tanaman ini sebenarnya berasal dari Afrika—lalu menyatu di dapur kita."),
        ("Kluwek: Biji Beracun yang Jadi Jiwa Rawon", "kluwek-biji-beracun-jiwa-rawon", "Kluwek", "Jika salah olah bisa memabukkan, tapi setelah difermentasi kluwek jadi hitam pekat yang gurih."),
        ("Ketumbar: Saudara Jintan yang Harum", "ketumbar-saudara-jintan", "Ketumbar", "Biji kecil ini adalah kunci kerenyahan tempe goreng dan gurihnya ayam bacem."),
        ("Kapulaga Jawa: Rempah Hangat Terlupakan", "kapulaga-jawa-rempah-hangat", "Kapulaga", "Berbeda dengan kapulaga hijau India, kapulaga lokal punya aroma kamper yang khas di gulai."),
        ("Bunga Lawang: Bintang Delapan di Kuah Kaldu", "bunga-lawang-bintang-delapan", "Bunga Lawang", "Pengaruh Tionghoa membawa bunga lawang ke dalam semur dan kuah bakso Nusantara."),
        ("Andaliman: Merica Batak yang Bikin Lidah Bergetar", "andaliman-merica-batak", "Andaliman", "Sensasi kebas dan aroma sitrus andaliman tidak bisa digantikan oleh cabai mana pun."),
    ],
    "Sejarah Makanan": [
        ("Soto: Dari Jajanan Kuli hingga Kuliner Nasional", "soto-jajanan-kuli-kuliner-nasional", "Soto", "Bagaimana caudo dari Tiongkok beradaptasi menjadi puluhan varian soto di seluruh Indonesia?"),
        ("Rendang: Filosofi Sabar dari Minangkabau", "rendang-filosofi-sabar-minangkabau", "Rendang", "Rendang bukan sekadar makanan, melainkan bekal perjalanan jauh perantau Minang yang tahan berbulan-bulan."),
        ("Rawon: Sup Hitam Tertua dari Jawa Timur", "rawon-sup-hitam-jawa-timur", "Rawon", "Nama 'rarawwan' sudah tercatat di prasasti abad ke-10—seperti apa rasanya dulu?"),
        ("Gudeg: Lahir dari Hutan Mentaok Mataram", "gudeg-hutan-mentaok-mataram", "Gudeg", "Konon prajurit Mataram mengaduk nangka muda dan santan dalam kuali besar—dari situlah kata 'hangudeg' lahir."),
        ("Kerak Telor: Kreativitas Betawi dari Kelapa", "kerak-telor-kreativitas-betawi", "Kerak Telor", "Berawal dari melimpahnya kelapa di Batavia, lahirlah jajanan ikonik tanpa minyak goreng ini."),
        ("Pempek: Perpaduan Ikan Sungai dan Tionghoa", "pempek-ikan-sungai-tionghoa", "Pempek", "Mengapa jajanan Palembang ini dinamai dari panggilan 'apek' untuk pedagang Tionghoa?"),
        ("Coto Makassar: Hidangan Bangsawan Kerajaan Gowa", "coto-makassar-kerajaan-gowa", "Coto Makassar", "Dulunya disajikan untuk pengawal kerajaan Gowa dengan puluhan jenis rempah penambah stamina."),
        ("Nasi Goreng: Cara Cerdas Menyelamatkan Nasi Sisa", "nasi-goreng-menyelamatkan-nasi-sisa", "Nasi Goreng", "Dari dapur rumah tangga hemat hingga menjadi hidangan diplomasi Indonesia di dunia."),
        ("Gado-Gado: Salad Nusantara Berbumbu Kacang", "gado-gado-salad-nusantara", "Gado-Gado", "Kacang tanah baru masuk lewat Portugis dan Spanyol, lalu melahirkan saus kacang ikonik kita."),
        ("Sate: Evolusi Daging Panggang di Jawa", "sate-evolusi-daging-panggang", "Sate", "Terinspirasi kebab pedagang Muslim Arab-India, lalu diadaptasi dengan bumbu kecap dan kacang."),
        ("Bakso: Dari Kuah Babi ke Daging Sapi Halal", "bakso-dari-kuah-babi-ke-sapi", "Bakso", "Kata 'bak-so' berasal dari bahasa Hokkien, lalu bertransformasi total di lidah Nusantara."),
        ("Lumpia Semarang: Kisah Cinta Dua Budaya", "lumpia-semarang-kisah-cinta", "Lumpia", "Perpaduan Tionghoa dan Jawa dalam satu gulungan rebung manis yang lahir pada abad ke-19."),
        ("Papeda: Bubur Sagu Penopang Hidup Timur", "papeda-bubur-sagu-timur", "Papeda", "Sebelum beras mendominasi, sagu adalah sumber karbohidrat utama masyarakat Maluku dan Papua."),
        ("Tinutuan: Bubur Manado Simbol Kebersamaan", "tinutuan-bubur-manado", "Tinutuan", "Lahir di masa sulit, bubur penuh sayuran ini menjadi lambang kerukunan warga Manado."),
        ("Ayam Betutu: Sajian Upacara Pulau Dewata", "ayam-betutu-upacara-bali", "Ayam Betutu", "Dimasak perlahan dengan sekam padi, ayam betutu awalnya adalah persembahan suci di Bali."),
        ("Babi Guling hingga Bebek Betutu: Teknik Panggang Bali", "teknik-panggang-bali", "Bebek Betutu", "Mengapa teknik membungkus daun pisang dan memanggang lambat begitu penting di Bali?"),
        ("Nasi Uduk: Jejak Melayu di Tanah Betawi", "nasi-uduk-jejak-melayu-betawi", "Nasi Uduk", "Konon dibawa dari tradisi nasi lemak Melayu dan disesuaikan dengan selera sarapan Jakarta."),
        ("ketupat: Simbol Maaf Sejak Era Sunan Kalijaga", "ketupat-simbol-maaf-kalijaga", "Ketupat", "Anyaman janur bukan sekadar pembungkus beras, melainkan filosofi 'ngaku lepat'."),
        ("Opor Ayam: Hidangan Lebaran Hasil Akulturasi", "opor-ayam-akulturasi-lebaran", "Opor Ayam", "Perpaduan teknik kari India dengan santan dan rempah lembut khas Jawa."),
        ("Mie Aceh: Persimpangan Jalur Dagang Samudra Hindia", "mie-aceh-jalur-dagang", "Mie Aceh", "Pengaruh Tiongkok pada mi bertemu rempah kari India dan kekayaan laut Aceh."),
    ],
    "Minuman Tradisional": [
        ("Jamu Kunyit Asam: Resep Keraton yang Mendunia", "jamu-kunyit-asam-keraton", "Jamu Kunyit Asam", "Sudah tercatat sejak ratusan tahun lalu di relief Candi Borobudur dan naskah keraton."),
        ("Wedang Jahe: Penghangat Malam di Tanah Jawa", "wedang-jahe-penghangat-malam", "Wedang Jahe", "Dari kata 'wedang' (air panas), minuman ini jadi teman setia ronda malam dan musim hujan."),
        ("Es Cendol: Manis Gula Aren dari Priangan", "es-cendol-gula-aren-priangan", "Es Cendol", "Nama cendol konon berasal dari kata 'jendol'—sensasi kenyal saat melewati saringan."),
        ("Bandrek: Racikan Rempah Pegunungan Sunda", "bandrek-rempah-pegunungan-sunda", "Bandrek", "Udara dingin Priangan melahirkan minuman jahe, gula merah, dan serai yang menghangatkan."),
        ("Bajigur: Santan Hangat Peneman Singkong Rebus", "bajigur-santan-hangat", "Bajigur", "Dulu dijajakan keliling dengan pikulan bambu dan lampu minyak di malam hari."),
        ("Sekoteng: Minuman Hangat Jejak Peranakan", "sekoteng-jejak-peranakan", "Sekoteng", "Berasal dari kata Hokkien 'su ko thung', lalu diisi kolang-kaling dan roti tawar."),
        ("Bir Pletok: Bir Halal Kebanggaan Betawi", "bir-pletok-betawi", "Bir Pletok", "Dibuat masyarakat Betawi untuk menandingi bir Belanda—tanpa alkohol, tapi kaya rempah."),
        ("Wedang Uwuh: Minuman 'Sampah' Raja Mataram", "wedang-uwuh-raja-mataram", "Wedang Uwuh", "Disebut 'uwuh' karena daun-daun rempahnya terlihat seperti sampah, tapi khasiatnya luar biasa."),
        ("Teh Talua: Energi Pagi Perantau Minang", "teh-talua-perantau-minang", "Teh Talua", "Kuning telur dikocok hingga berbusa lalu diseduh teh panas—kopi susu versi Minangkabau."),
        ("Kopi Joss: Bara Arang di Gelas Yogyakarta", "kopi-joss-arang-yogyakarta", "Kopi Joss", "Berawal dari ide pedagang angkringan tahun 1960-an untuk menetralkan asam lambung."),
        ("Sarabba: Minuman Jahe Santan dari Makassar", "sarabba-jahe-santan-makassar", "Sarabba", "Saudara jauh bandrek dari Sulawesi Selatan yang sering dipadukan dengan kuning telur."),
        ("Es Dawet Ayu: Ikon Segar dari Banjarnegara", "es-dawet-ayu-banjarnegara", "Es Dawet Ayu", "Mengapa gerobak dawet selalu punya dua tokoh pewayangan di atasnya?"),
        ("Es Doger: Dari Pikulan Bandung ke Jakarta", "es-doger-pikulan-bandung", "Es Doger", "Singkatan dari 'dorong gerobak', es serut santan ini dulu hanya berisi kelapa dan tapai."),
        ("Wedang Ronde: Bola Ketan Simbol Kehangatan", "wedang-ronde-simbol-kehangatan", "Wedang Ronde", "Adaptasi dari Tangyuan Tiongkok yang menyimbolkan keutuhan keluarga."),
        ("Es Selendang Mayang: Jajanan Langka Betawi", "es-selendang-mayang-betawi", "Es Selendang Mayang", "Lapisan warna-warninya terinspirasi dari selendang penari tradisional Betawi."),
        ("STMJ: Susu Telur Madu Jahe Penjaga Stamina", "stmj-penjaga-stamina", "STMJ", "Racikan sederhana warung tenda Jawa Timur yang jadi andalan pekerja malam."),
        ("Kopi Tubruk: Cara Paling Jujur Menikmati Kopi", "kopi-tubruk-menikmati-kopi", "Kopi Tubruk", "Tanpa filter kertas, kopi tubruk adalah warisan cara seduh rakyat sejak era tanam paksa."),
        ("Beras Kencur: Jamu Pertama yang Disukai Anak", "beras-kencur-jamu-anak", "Beras Kencur", "Rasa manis dan aroma kencur yang segar membuat jamu ini paling ramah di lidah."),
        ("Sinom: Daun Asam Muda Penyejuk Tubuh", "sinom-daun-asam-muda", "Sinom", "Jamu tradisional Jawa Timur yang memanfaatkan pucuk daun asam jawa muda."),
        ("Es Pisang Ijo: Hidangan Penutup Kerajaan Bugis", "es-pisang-ijo-bugis", "Es Pisang Ijo", "Pisang berbalut adonan hijau pandan dengan bubur sumsum dan sirup merah khas Makassar."),
    ],
    "Resep & Rahasia Dapur": [
        ("Bumbu Dasar Kuning: Kunci Dapur Cepat", "bumbu-dasar-kuning", "Bumbu Dasar Kuning", "Satu toples bumbu dasar kuning bisa jadi soto, opor, ayam goreng, hingga nasi kuning."),
        ("Fermentasi Tempe: Sains Mikroba Nusantara", "fermentasi-tempe-sains-mikroba", "Fermentasi Tempe", "Jamur Rhizopus mengubah kedelai menjadi superfood murah yang diakui dunia."),
        ("Sambal Terasi: Seni Mengulek vs Blender", "sambal-terasi-ulek-vs-blender", "Sambal Terasi", "Mengapa sambal yang diulek di cobek batu rasanya selalu lebih nikmat daripada diblender?"),
        ("Bumbu Dasar Merah: Rahasia Balado dan Sambal Goreng", "bumbu-dasar-merah", "Bumbu Dasar Merah", "Kombinasi cabai merah, bawang merah, dan bawang putih yang wajib ada di kulkas."),
        ("Bumbu Dasar Putih: Fondasi Opor dan Sayur Lodeh", "bumbu-dasar-putih", "Bumbu Dasar Putih", "Tanpa kunyit dan cabai, bumbu putih mengandalkan kemiri untuk rasa gurih yang lembut."),
        ("Cara Memasak Santan Agar Tidak Pecah", "memasak-santan-tidak-pecah", "Santan", "Api kecil dan aduk terus adalah aturan emas agar kuah gulai tetap mulus."),
        ("Rahasia Renyahnya Gorengan Tanpa Tepung Instan", "rahasia-renyah-gorengan", "Tepung Gorengan", "Campuran tepung beras, sedikit tapioka, dan air dingin menciptakan kerenyahan tahan lama."),
        ("Teknik Membakar Terasi Sebelum Diulek", "teknik-membakar-terasi", "Terasi", "Terasi mentah berbau tajam—membakarnya sebentar melepaskan aroma umami terbaik."),
        ("Memilih Kluwek yang Bagus untuk Rawon", "memilih-kluwek-bagus", "Kluwek", "Kocok bijinya: jika berbunyi, isinya sudah kering; yang bagus terasa berat dan padat."),
        ("Cara Mengurangi Pahit Daun Pepaya", "mengurangi-pahit-daun-pepaya", "Daun Pepaya", "Rebus bersama tanah liat atau daun jambu biji—trik dapur nenek moyang yang terbukti ampuh."),
        ("Menghilangkan Bau Tanah pada Ikan Air Tawar", "hilangkan-bau-tanah-ikan", "Ikan Air Tawar", "Perasan jeruk nipis dan garam bukan cuma soal rasa, tapi reaksi kimia penetral bau."),
        ("Teknikungkep Ayam Agar Bumbu Meresap ke Tulang", "teknik-ungkep-ayam", "Ayam Ungkep", "Memasak perlahan dengan sedikit air membuat serat daging menyerap rempah secara maksimal."),
        ("Rahasia Kuah Soto Bening yang Tetap Kaya Rasa", "kuah-soto-bening-kaya-rasa", "Kuah Soto", "Merebus tulang dengan api kecil tanpa mendidih keras menjaga kaldu tetap jernih."),
        ("Cara Membuat Minyak Bawang untuk Bakmi", "membuat-minyak-bawang", "Minyak Bawang", "Goreng bawang putih cincang di minyak dingin hingga keemasan—jangan sampai gosong!"),
        ("Menggoreng Bawang Merah Agar Renyah Tahan Lama", "menggoreng-bawang-merah-renyah", "Bawang Goreng", "Taburi sedikit garam sebelum digoreng dan tiriskan di atas kertas penyerap minyak."),
        ("Membuat Acar Kuning yang Segar dan Tahan Lama", "membuat-acar-kuning", "Acar Kuning", "Perpaduan cuka, gula, dan kunyit tumis menciptakan pelengkap sempurna untuk nasi goreng."),
        ("Teknik Mengukus Kue Tradisional Agar Tidak Bantat", "mengukus-kue-tradisional", "Kue Tradisional", "Bungkus tutup panci dengan kain bersih agar uap air tidak menetes ke adonan."),
        ("Rahasia Bumbu Kacang yang Tidak Terlalu Berminyak", "bumbu-kacang-tidak-berminyak", "Bumbu Kacang", "Sangrai kacang daripada menggorengnya untuk hasil saus gado-gado yang lebih ringan."),
        ("Cara Menyimpan Cabai Segar Hingga Sebulan", "menyimpan-cabai-segar", "Cabai", "Buang tangkainya dan simpan bersama satu siung bawang putih di wadah kedap udara."),
        ("Mengolah Rebung Agar Tidak Bau Pesing", "mengolah-rebung-tidak-pesing", "Rebung", "Rebus rebung dua kali dengan air garam dan daun salam sebelum dimasak menjadi lumpia."),
    ],
    "Sejarah & Ekonomi Kuliner": [
        ("Jalur Rempah: Jaringan Dagang Tertua Nusantara", "jalur-rempah-jaringan-dagang", "Jalur Rempah", "Jauh sebelum Jalur Sutra terkenal, pelaut Nusantara sudah berlayar membawa rempah ke Madagaskar."),
        ("VOC di Maluku: Monopoli Pala dan Cengkeh", "voc-maluku-monopoli-pala-cengkeh", "VOC di Maluku", "Bagaimana perusahaan dagang pertama di dunia memaksakan monopoli berdarah di Kepulauan Banda?"),
        ("Pengaruh Tionghoa di Dapur Nusantara", "pengaruh-tionghoa-dapur-nusantara", "Pengaruh Tionghoa", "Dari wajan penggorengan hingga kecap, tahu, dan mi—seberapa besar jejak Tionghoa di meja kita?"),
        ("Cultuurstelsel: Tanam Paksa Kopi dan Tebu", "cultuurstelsel-kopi-dan-tebu", "Cultuurstelsel", "Sistem tanam paksa abad ke-19 mengubah lanskap pertanian Jawa dan melahirkan budaya ngopi rakyat."),
        ("Rijsttafel: Jamuan Kolonial yang Lahir dari Nusantara", "rijsttafel-jamuan-kolonial", "Rijsttafel", "Bagaimana orang Belanda memamerkan puluhan hidangan Nusantara dalam satu meja panjang?"),
        ("Perdagangan Garam: Emas Putih Kerajaan Maritim", "perdagangan-garam-kerajaan-maritim", "Garam", "Sebelum ada kulkas, garam adalah komoditas strategis untuk mengawetkan ikan dan daging."),
        ("Pelabuhan Banten: Pusat Lada Dunia Abad ke-16", "pelabuhan-banten-pusat-lada", "Lada Banten", "Kapal-kapal dari Tiongkok, Arab, hingga Eropa berlabuh di Banten hanya untuk membeli lada."),
        ("Masuknya Kacang Tanah dari Dunia Baru", "masuknya-kacang-tanah", "Kacang Tanah", "Tanpa pelayaran Portugis dan Spanyol, kita mungkin tidak akan pernah mengenal bumbu pecel dan sate."),
        ("Gula Aren vs Gula Tebu: Ekonomi Manis Nusantara", "gula-aren-vs-gula-tebu", "Gula Aren", "Pabrik gula kolonial menggeser gula aren rakyat menjadi industri perkebunan raksasa."),
        ("Beras sebagai Alat Politik Kerajaan Jawa", "beras-alat-politik-kerajaan-jawa", "Beras", "Menguasai lumbung padi di Jawa berarti menguasai kekuatan militer dan perdagangan."),
        ("Pengaruh India pada Kari dan Gulai Nusantara", "pengaruh-india-kari-gulai", "Gulai", "Pedagang Gujarat dan Tamil membawa konsep kuah rempah kental yang lalu diadaptasi santan lokal."),
        ("Jejak Arab dalam Kuliner Pesisir dan Nusantara", "jejak-arab-kuliner-pesisir", "Nasi Kebuli", "Dari martabak hingga nasi kebuli, akulturasi Arab terasa kuat di kota-kota pelabuhan."),
        ("Kedai Kopi Tionghoa: Ruang Publik Pertama", "kedai-kopi-tionghoa-ruang-publik", "Kopi Tiam", "Kopi tiam menjadi tempat bertemunya berbagai etnis untuk bertukar kabar dan berdagang."),
        ("Industri Kecap Lokal: Dari Usaha Keluarga ke Nasional", "industri-kecap-lokal", "Kecap Manis", "Penambahan gula kelapa ke dalam saus kedelai Tionghoa melahirkan kecap manis khas Indonesia."),
        ("Kerupuk: Dari Makanan Sisa hingga Industri Desa", "kerupuk-industri-desa", "Kerupuk", "Bagaimana adonan tepung dan ikan sisa menjadi camilan wajib di setiap meja makan Indonesia?"),
        ("Pasar Tradisional: Jantung Ekonomi Kuliner Rakyat", "pasar-tradisional-ekonomi-kuliner", "Pasar Tradisional", "Sejak era Majapahit, pasar pagi menjadi tempat bertemunya petani rempah dan pembeli kota."),
        ("Ekspor Vanili dan Kayu Manis Indonesia Hari Ini", "ekspor-vanili-kayu-manis", "Vanili", "Indonesia masih menjadi salah satu pemasok vanili dan kayu manis terbesar di pasar global."),
        ("Warung Tegal: Ekosistem Kuliner Pekerja Kota", "warung-tegal-ekosistem-kuliner", "Warteg", "Bagaimana jaringan keluarga dari Tegal membangun ribuan warung makan murah di Jabodetabek?"),
        ("Kuliner sebagai Diplomasi Budaya Indonesia", "kuliner-diplomasi-budaya", "Gastrodiplomasi", "Dari rendang hingga soto, makanan kini menjadi duta budaya Indonesia di panggung dunia."),
        ("Masa Depan Pangan Lokal: Sagu, Sorgum, dan Porang", "masa-depan-pangan-lokal", "Pangan Lokal", "Mengapa kembali ke bahan pangan lokal penting bagi ketahanan pangan Indonesia masa depan?"),
    ],
}


def main() -> None:
    repo_root = Path(__file__).resolve().parent.parent
    out_path = repo_root / "00_tema" / "kalender_100_tema.csv"
    out_path.parent.mkdir(parents=True, exist_ok=True)

    # Verify 20 themes per category
    for cat in CATEGORIES:
        count = len(THEMES_BY_CATEGORY[cat])
        if count != 20:
            raise ValueError(f"Kategori '{cat}' harus berisi 20 tema, ditemukan {count}")

    today_wib = datetime.now(WIB).date()

    rows = []
    for day_idx in range(100):
        hari = day_idx + 1
        tanggal = (today_wib + timedelta(days=day_idx)).strftime("%Y-%m-%d")
        cat = CATEGORIES[day_idx % len(CATEGORIES)]
        item_idx = day_idx // len(CATEGORIES)
        judul_tema, slug, bahan_utama, hook = THEMES_BY_CATEGORY[cat][item_idx]

        rows.append({
            "hari": hari,
            "tanggal": tanggal,
            "kategori": cat,
            "judul_tema": judul_tema,
            "slug": slug,
            "bahan_utama": bahan_utama,
            "sudut_cerita_hook": hook,
            "status": "belum",
        })

    fieldnames = [
        "hari",
        "tanggal",
        "kategori",
        "judul_tema",
        "slug",
        "bahan_utama",
        "sudut_cerita_hook",
        "status",
    ]

    with out_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Berhasil membuat {out_path} dengan {len(rows)} baris tema (mulai {today_wib}).")


if __name__ == "__main__":
    main()
