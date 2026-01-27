-- DIFFERENT COMPANIES WITH SIMILAR NAMES (FUZZY MATCHING TEST)

INSERT INTO ben_tham_gia_dim
(ma_so_thue, ten_ben, dia_chi, so_tai_khoan, ten_ngan_hang, chi_nhanh)
VALUES
-- Similar to "V.A.N" 
('0317882100', 'CÔNG TY TNHH V.A.N LOGISTICS', 'Quận 1, TP.HCM', '34501270', 'ACB', 'CN Quận 1'),
('0317882101', 'CÔNG TY TNHH VAN PHÚC', 'Quận 3, TP.HCM', '34501271', 'VPBank', 'CN Quận 3'),
('0317882102', 'CÔNG TY TNHH VẠN AN', 'Bình Thạnh, TP.HCM', '34501272', 'ACB', 'CN Bình Thạnh'),
('0317882103', 'CÔNG TY TNHH VẠN NIÊN', 'Quận 5, TP.HCM', '34501273', 'TPBank', 'CN Quận 5'),

-- Similar to "D&D" 
('0101234570', 'CÔNG TY TNHH D&D FOOD', 'Quận 7, TP.HCM', '99887770', 'Vietcombank', 'CN Phú Mỹ Hưng'),
('0101234571', 'CÔNG TY TNHH D&D TECH', 'Quận 2, TP.HCM', '99887771', 'Techcombank', 'CN Quận 2'),
('0101234572', 'CÔNG TY TNHH ĐẠI DƯƠNG', 'Quận 10, TP.HCM', '99887772', 'MB Bank', 'CN Quận 10'),

-- Similar to "MAY VIỆT" 
('0309988780', 'CÔNG TY CỔ PHẦN MAY VIỆT TIẾN', 'Tân Bình, TP.HCM', '66778900', 'BIDV', 'CN Tân Bình'),
('0309988781', 'CÔNG TY CỔ PHẦN MAY VIỆT THẮNG', 'Bình Tân, TP.HCM', '66778901', 'Agribank', 'CN Bình Tân'),
('0309988782', 'CÔNG TY CỔ PHẦN MAY VIỆT HƯNG', 'Long An', '66778902', 'BIDV', 'CN Long An'),
('0309988783', 'CÔNG TY CỔ PHẦN DỆT MAY VIỆT NAM', 'Đồng Nai', '66778903', 'VietinBank', 'CN Đồng Nai'),
('0309988784', 'CÔNG TY TNHH MAY MẶC VIỆT', 'Bình Dương', '66778904', 'Sacombank', 'CN Bình Dương'),

-- Similar to "AN PHÁT"
('0203344560', 'CÔNG TY TNHH THƯƠNG MẠI AN PHÁT FOOD', 'Hà Nội', '11223350', 'Techcombank', 'CN Hoàn Kiếm'),
('0203344561', 'CÔNG TY TNHH AN PHÁT PHÁT TRIỂN', 'Hà Nội', '11223351', 'VPBank', 'CN Cầu Giấy'),
('0203344562', 'CÔNG TY CỔ PHẦN AN PHÁT HOLDINGS', 'Hải Phòng', '11223352', 'MB Bank', 'CN Hải Phòng'),
('0203344563', 'CÔNG TY TNHH AN PHƯỚC', 'Hà Nội', '11223353', 'Techcombank', 'CN Đống Đa'),
('0203344564', 'CÔNG TY TNHH AN PHÚ THỊNH', 'Bắc Ninh', '11223354', 'BIDV', 'CN Bắc Ninh'),

-- Similar to "MINH LONG"
('0405566780', 'CÔNG TY TNHH SẢN XUẤT MINH LONG CERAMIC', 'Bình Dương', '55667790', 'Sacombank', 'CN Bình Dương'),
('0405566781', 'CÔNG TY TNHH MINH LONG PHÁT', 'Đà Nẵng', '55667791', 'VietinBank', 'CN Đà Nẵng'),
('0405566782', 'CÔNG TY CỔ PHẦN MINH LONG GROUP', 'TP.HCM', '55667792', 'ACB', 'CN Quận 1'),
('0405566783', 'CÔNG TY TNHH MINH LUÂN', 'Cần Thơ', '55667793', 'Sacombank', 'CN Cần Thơ'),
('0405566784', 'CÔNG TY TNHH SẢN XUẤT MINH PHONG', 'Huế', '55667794', 'BIDV', 'CN Huế'),

-- Completely unrelated companies 
('0501122334', 'CÔNG TY TNHH HOÀNG GIA FURNITURE', 'TP.HCM', '77889900', 'OCB', 'CN Quận 1'),
('0601122335', 'CÔNG TY CỔ PHẦN THỰC PHẨM SÀI GÒN', 'TP.HCM', '77889901', 'Eximbank', 'CN Quận 3'),
('0701122336', 'CÔNG TY TNHH XÂY DỰNG ĐÔNG Á', 'Hà Nội', '77889902', 'SeABank', 'CN Hà Nội');
