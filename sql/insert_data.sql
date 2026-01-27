-- 1. ROLES
INSERT INTO vai_tro_ben_dim (ten_vai_tro) VALUES
('Bên bán'),
('Bên mua');

-- 2. PARTIES / COMPANIES
INSERT INTO ben_tham_gia_dim
(ma_so_thue, ten_ben, dia_chi, so_tai_khoan, ten_ngan_hang, chi_nhanh)
VALUES
('0317882093', 'CÔNG TY TNHH V.A.N', 'TP Thủ Đức, TP.HCM', '34501267', 'ACB', 'CN Chợ Lớn'),
('0101234567', 'CÔNG TY TNHH D&D', 'Quận 7, TP.HCM', '99887766', 'Vietcombank', 'CN Sài Gòn'),
('0309988776', 'CÔNG TY CỔ PHẦN MAY VIỆT', 'Bình Tân, TP.HCM', '66778899', 'BIDV', 'CN Bình Tây'),
('0203344556', 'CÔNG TY TNHH THƯƠNG MẠI AN PHÁT', 'Hà Nội', '11223344', 'Techcombank', 'CN Hà Nội'),
('0405566778', 'CÔNG TY TNHH SẢN XUẤT MINH LONG', 'Đà Nẵng', '55667788', 'Sacombank', 'CN Đà Nẵng');

-- 3. REPRESENTATIVES
INSERT INTO dai_dien_dim (ten_dai_dien, chuc_vu) VALUES
('Huỳnh Văn Phòng', 'Giám đốc'),
('Nguyễn Thị Lan', 'Giám đốc'),
('Trần Minh Hùng', 'Trưởng phòng mua hàng'),
('Lê Quốc Bảo', 'Giám đốc điều hành'),
('Phạm Thị Mai', 'Trưởng phòng kinh doanh');

-- 4. DATE DIMENSION
INSERT INTO ngay_dim (ngay, thang, nam) VALUES
('2023-01-10', 1, 2023),
('2023-03-15', 3, 2023),
('2023-06-20', 6, 2023),
('2023-09-05', 9, 2023),
('2023-12-20', 12, 2023),
('2024-03-10', 3, 2024),
('2024-06-25', 6, 2024);

-- 5. PRODUCTS
INSERT INTO san_pham_dim (ten_san_pham, don_vi_tinh, don_gia) VALUES
('Vải cotton', 'Mét', 15570),
('Vải kaki', 'Mét', 21000),
('Vải jean', 'Mét', 32000),
('Áo thể thao', 'Cái', 120000),
('Quần thể thao', 'Cái', 150000),
('Máy may công nghiệp', 'Chiếc', 45000000);

-- 6. CONTRACTS
INSERT INTO hop_dong_fact
(ma_ngay_ky, ma_ngay_han_thanh_toan, so_hop_dong, ten_hop_dong, co_so_phap_ly, gia_tri_hop_dong)
VALUES
(1, 5, 'HD-001/2023', 'Hợp đồng mua bán vải cotton', 'Căn cứ Bộ luật Dân sự', 441876000),
(2, 5, 'HD-002/2023', 'Hợp đồng mua bán vải kaki', 'Theo thỏa thuận hai bên', 315000000),
(3, 5, 'HD-003/2023', 'Hợp đồng mua bán vải jean', 'Theo hợp đồng kinh tế', 512000000),
(4, 7, 'HD-004/2023', 'Hợp đồng mua bán áo thể thao', 'Căn cứ pháp luật hiện hành', 240000000),
(6, 7, 'HD-005/2024', 'Hợp đồng mua máy may', 'Theo nhu cầu sản xuất', 90000000);

-- 7. CONTRACT DETAILS
INSERT INTO chi_tiet_hop_dong_fact
(ma_san_pham, so_luong, thanh_tien, gia_tri_vat, thanh_tien_sau_thue)
VALUES
(1, 25800, 401706000, 40170000, 441876000),
(2, 15000, 285000000, 30000000, 315000000),
(3, 16000, 464000000, 48000000, 512000000),
(4, 2000, 220000000, 20000000, 240000000),
(6, 2, 81818182, 8181818, 90000000);

-- 8. CONTRACT ↔ DETAIL LINKS
INSERT INTO hop_dong_chi_tiet_bridge VALUES
(1,1),
(2,2),
(3,3),
(4,4),
(5,5);

-- 9. PARTY ROLES IN CONTRACTS
-- ROLE IDs: 1 = Bên bán, 2 = Bên mua
INSERT INTO vai_tro_hop_dong_bridge VALUES (1,1,1,1);
INSERT INTO vai_tro_hop_dong_bridge VALUES (2,2,1,2);

INSERT INTO vai_tro_hop_dong_bridge VALUES (3,1,2,3);
INSERT INTO vai_tro_hop_dong_bridge VALUES (2,2,2,2);

INSERT INTO vai_tro_hop_dong_bridge VALUES (1,1,3,1);
INSERT INTO vai_tro_hop_dong_bridge VALUES (4,2,3,4);

INSERT INTO vai_tro_hop_dong_bridge VALUES (3,1,4,3);
INSERT INTO vai_tro_hop_dong_bridge VALUES (5,2,4,5);

INSERT INTO vai_tro_hop_dong_bridge VALUES (5,1,5,5);
INSERT INTO vai_tro_hop_dong_bridge VALUES (1,2,5,1);

-- 10. CONTRACT CLAUSES
INSERT INTO dieu_khoan_dim (ten_dieu_khoan, chi_tiet_dieu_khoan) VALUES
('Thanh toán', 'Thanh toán chuyển khoản trong vòng 180 ngày'),
('Giao hàng', 'Giao hàng tại kho bên mua'),
('Bảo hành', 'Bảo hành sản phẩm trong 12 tháng'),
('Phạt vi phạm', 'Phạt 5% giá trị hợp đồng nếu vi phạm'),
('Giải quyết tranh chấp', 'Thương lượng trước, sau đó khởi kiện');


-- 11. CLAUSE ↔ CONTRACT LINKS
INSERT INTO dieu_khoan_hop_dong_bridge VALUES
(1,1),(2,1),(5,1),
(1,2),(2,2),(4,2),
(1,3),(3,3),(5,3),
(1,4),(2,4),(3,4),
(1,5),(3,5);


INSERT INTO trang_thai_bang_embedding (ten_bang, id_cuoi_cung_embed) VALUES
    ('ben_tham_gia_dim', 0),
    ('dai_dien_dim', 0);
