-- DIMENSION TABLES

CREATE TABLE vai_tro_ben_dim (
    ma_vai_tro SERIAL PRIMARY KEY,
    ten_vai_tro VARCHAR(50) NOT NULL
);

CREATE TABLE dai_dien_dim (
    ma_dai_dien SERIAL PRIMARY KEY,
    ten_dai_dien VARCHAR(100) NOT NULL,
    chuc_vu VARCHAR(100)
);

CREATE TABLE ben_tham_gia_dim (
    ma_ben SERIAL PRIMARY KEY,
    ma_so_thue VARCHAR(20) UNIQUE NOT NULL,
    ten_ben VARCHAR(255) NOT NULL,
    dia_chi VARCHAR(500),
    so_tai_khoan VARCHAR(50),
    ten_ngan_hang VARCHAR(255),
    chi_nhanh VARCHAR(255)
);

CREATE TABLE ngay_dim (
    ma_ngay SERIAL PRIMARY KEY,
    ngay DATE NOT NULL,
    thang SMALLINT NOT NULL CHECK (thang BETWEEN 1 AND 12),
    nam SMALLINT NOT NULL CHECK (nam >= 1900)
);

CREATE TABLE dieu_khoan_dim (
    ma_dieu_khoan SERIAL PRIMARY KEY,
    ten_dieu_khoan VARCHAR(255),
    chi_tiet_dieu_khoan TEXT
);

CREATE TABLE san_pham_dim (
    ma_san_pham SERIAL PRIMARY KEY,
    ten_san_pham VARCHAR(255) NOT NULL,
    don_vi_tinh VARCHAR(50),
    don_gia NUMERIC(18,2) NOT NULL CHECK (don_gia >= 0)
);

-- FACT TABLES

CREATE TABLE hop_dong_fact (
    ma_hop_dong SERIAL PRIMARY KEY,
    ma_ngay_ky INT NOT NULL,
    ma_ngay_han_thanh_toan INT,
    so_hop_dong VARCHAR(50) NOT NULL,
    ten_hop_dong VARCHAR(255),
    co_so_phap_ly TEXT,
    gia_tri_hop_dong NUMERIC(18,2) NOT NULL CHECK (gia_tri_hop_dong >= 0),

    CONSTRAINT fk_hd_ngay_ky
        FOREIGN KEY (ma_ngay_ky) REFERENCES ngay_dim(ma_ngay),
    CONSTRAINT fk_hd_ngay_han_tt
        FOREIGN KEY (ma_ngay_han_thanh_toan) REFERENCES ngay_dim(ma_ngay)
);

CREATE TABLE chi_tiet_hop_dong_fact (
    ma_chi_tiet_hop_dong SERIAL PRIMARY KEY,
    ma_san_pham INT NOT NULL,
    so_luong INT NOT NULL CHECK (so_luong > 0),
    thanh_tien NUMERIC(18,2) NOT NULL CHECK (thanh_tien >= 0),
    gia_tri_vat NUMERIC(18,2) NOT NULL CHECK (gia_tri_vat >= 0),
    thanh_tien_sau_thue NUMERIC(18,2) NOT NULL CHECK (thanh_tien_sau_thue >= 0),

    CONSTRAINT fk_cthd_san_pham
        FOREIGN KEY (ma_san_pham) REFERENCES san_pham_dim(ma_san_pham)
);

-- BRIDGE TABLES

CREATE TABLE vai_tro_hop_dong_bridge (
    ma_ben INT NOT NULL,
    ma_vai_tro INT NOT NULL,
    ma_hop_dong INT NOT NULL,
    ma_dai_dien INT,

    PRIMARY KEY (ma_ben, ma_vai_tro, ma_hop_dong),

    CONSTRAINT fk_vt_ben
        FOREIGN KEY (ma_ben) REFERENCES ben_tham_gia_dim(ma_ben),
    CONSTRAINT fk_vt_vai_tro
        FOREIGN KEY (ma_vai_tro) REFERENCES vai_tro_ben_dim(ma_vai_tro),
    CONSTRAINT fk_vt_hop_dong
        FOREIGN KEY (ma_hop_dong) REFERENCES hop_dong_fact(ma_hop_dong),
    CONSTRAINT fk_vt_dai_dien
        FOREIGN KEY (ma_dai_dien) REFERENCES dai_dien_dim(ma_dai_dien)
);

CREATE TABLE hop_dong_chi_tiet_bridge (
    ma_hop_dong INT NOT NULL,
    ma_chi_tiet_hop_dong INT NOT NULL,

    PRIMARY KEY (ma_hop_dong, ma_chi_tiet_hop_dong),

    CONSTRAINT fk_hd_ct_hd
        FOREIGN KEY (ma_hop_dong) REFERENCES hop_dong_fact(ma_hop_dong),
    CONSTRAINT fk_ct_hd
        FOREIGN KEY (ma_chi_tiet_hop_dong)
            REFERENCES chi_tiet_hop_dong_fact(ma_chi_tiet_hop_dong)
);

CREATE TABLE dieu_khoan_hop_dong_bridge (
    ma_dieu_khoan INT NOT NULL,
    ma_hop_dong INT NOT NULL,

    PRIMARY KEY (ma_dieu_khoan, ma_hop_dong),

    CONSTRAINT fk_dk
        FOREIGN KEY (ma_dieu_khoan) REFERENCES dieu_khoan_dim(ma_dieu_khoan),
    CONSTRAINT fk_hd
        FOREIGN KEY (ma_hop_dong) REFERENCES hop_dong_fact(ma_hop_dong)
);


-- SYNC TRACKING TABLE
CREATE TABLE trang_thai_bang_embedding (
    ten_bang VARCHAR(50) PRIMARY KEY,
    id_cuoi_cung_embed INT NOT NULL DEFAULT 0,
    cap_nhat_luc TIMESTAMP DEFAULT NOW()
)