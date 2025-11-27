-- Tabel 1: Untuk data RKPD utama (level atas)
CREATE TABLE rkpd_kegiatan (
    sippp_rkpd_id INTEGER PRIMARY KEY,
    tahun SMALLINT,
    kodepemda VARCHAR(20),
    namapemda VARCHAR(255),
    kodeprovinsi VARCHAR(10),
    namaprovinsi VARCHAR(255),
    namaaplikasi VARCHAR(100),
    pengembangaplikasi VARCHAR(100),
    namatahapan VARCHAR(100),
    namajadwal VARCHAR(255),
    rpjmdtahunawal SMALLINT,
    rpjmdtahunakhir SMALLINT,
    kodeskpd VARCHAR(50),
    namaskpd TEXT,
    kodeunitskpd VARCHAR(50),
    namaunitskpd TEXT,
    kodeurusanprogram VARCHAR(20),
    namaurusanprogram TEXT,
    kodeurusanpelaksana VARCHAR(20),
    namaurusanpelaksana TEXT,
    kodeprogram VARCHAR(50),
    namaprogram TEXT,
    kodekegiatan VARCHAR(50),
    namakegiatan TEXT,
    kodesubkegiatan VARCHAR(50),
    namasubkegiatan TEXT,
    kodesumberdana VARCHAR(50),
    namasumberdana TEXT,
    indikatorsubkegiatan TEXT,
    targetsubkegiatan VARCHAR(100), -- Menggunakan VARCHAR jika target bisa non-numerik
    satuanindikatorsubkegiatan VARCHAR(100),
    nilaipagu BIGINT,
    kodedata VARCHAR(10),
    jeniscoa VARCHAR(10),
    kodesatker VARCHAR(20),
    nomorperkada VARCHAR(100),
    tanggalperkada TIMESTAMP,
    nomorperda VARCHAR(100),
    tanggalperda TIMESTAMP,
    -- Kolom lain yang bernilai null atau "-"
    hasilkegiatan TEXT,
    kode_lokasi VARCHAR(50),
    kodefungsi VARCHAR(50),
    kodesubfungsi VARCHAR(50),
    nama_lokasi TEXT,
    namafungsi TEXT,
    namaoutcome TEXT,
    namaoutput TEXT,
    namasubfungsi TEXT,
    satuanhasilkegiatan VARCHAR(100),
    satuanoutcome VARCHAR(100),
    satuanoutput VARCHAR(100),
    targethasilkegiatan TEXT,
    targetoutcome TEXT,
    targetoutput TEXT
);

-- Tabel 2: Untuk data usulan dari array "SIPPP"
CREATE TABLE sippp_usulan (
    sippp_usulan_id VARCHAR(50) PRIMARY KEY,
    sippp_rkpd_id INTEGER, -- ID RKPD yang terkait dengan usulan ini (contoh: 2592)
    tahun SMALLINT,
    pemda_kode VARCHAR(20),
    subkegiatan_kode VARCHAR(50),
    unitskpd_kode VARCHAR(50),
    misi_id VARCHAR(10),
    program_percepatan_id VARCHAR(10),
    subprogram_percepatan_id VARCHAR(10),
    status_usulan_id VARCHAR(10),
    status_usulan_nama VARCHAR(100),
    status_musrenbang_id VARCHAR(10),
    status_musrenbang_nama VARCHAR(100),
    kelompok_id VARCHAR(10),
    kelompok_nama VARCHAR(100),
    kewenangan_id VARCHAR(10),
    kewenangan_nama VARCHAR(100),
    klasifikasi_belanja_id VARCHAR(10),
    klasifikasi_belanja_nama VARCHAR(255),
    sumber_dana_id VARCHAR(10),
    sumber_dana_nama VARCHAR(255),
    volume VARCHAR(50),
    satuan_id VARCHAR(10),
    satuan_nama VARCHAR(100),
    pagu_anggaran BIGINT,
    volume_final VARCHAR(50),
    satuan_id_final VARCHAR(10),
    satuan_nama_final VARCHAR(100),
    pagu_anggaran_final BIGINT,
    sipd_skpd_id VARCHAR(50),
    keterangan TEXT,
    ruas TEXT,
    file_rab TEXT,
    file_kak TEXT
);

-- Tabel 3: Untuk data "lokasi" (relasi 1-ke-1 dengan sippp_usulan)
CREATE TABLE sippp_lokasi (
    sippp_usulan_id VARCHAR(50) PRIMARY KEY,
    provinsi_id VARCHAR(10),
    kabupaten_id VARCHAR(20),
    kecamatan_id VARCHAR(20),
    desakel_id VARCHAR(20),
    lokasi TEXT,
    latitude VARCHAR(50),
    longitude VARCHAR(50),
    alamat TEXT,
    CONSTRAINT fk_usulan
        FOREIGN KEY(sippp_usulan_id) 
        REFERENCES sippp_usulan(sippp_usulan_id)
        ON DELETE CASCADE -- Jika usulan dihapus, lokasinya juga terhapus
);

-- Tabel 4: Untuk data "data_dukung" (relasi 1-ke-1 dengan sippp_usulan)
CREATE TABLE sippp_data_dukung (
    sippp_usulan_id VARCHAR(50) PRIMARY KEY,
    data_title TEXT,
    data_content TEXT,
    CONSTRAINT fk_usulan
        FOREIGN KEY(sippp_usulan_id) 
        REFERENCES sippp_usulan(sippp_usulan_id)
        ON DELETE CASCADE -- Jika usulan dihapus, data dukungnya juga terhapus
);

CREATE INDEX idx_rkpd_tahun ON rkpd_kegiatan(tahun);
CREATE INDEX idx_rkpd_kodepemda ON rkpd_kegiatan(kodepemda);
CREATE INDEX idx_usulan_rkpd_id ON sippp_usulan(sippp_rkpd_id);


