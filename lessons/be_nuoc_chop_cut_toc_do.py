from manim import *
from studio_core import *
import numpy as np

use_serif_text()

# --------------------------------------------------------------------------- #
# 1. Kiểm chứng toán học & dựng hình 3D thực (R^3) trước khi render
# --------------------------------------------------------------------------- #
A0_CM = 40.0       # cạnh đáy dưới (cm)
A1_CM = 80.0       # cạnh đáy trên (cm)
H_CM = 120.0       # chiều cao bể (cm)
RATE = 1800.0      # tốc độ bơm (cm^3/phút)
T_TARGET = 25.0    # thời điểm xét (phút)

V_FULL = (H_CM / 3.0) * (A0_CM**2 + A1_CM**2 + A0_CM * A1_CM)
V_25 = RATE * T_TARGET
A_25 = (A0_CM**3 + V_25) ** (1.0 / 3.0)
H_25 = 3.0 * (A_25 - A0_CM)
DH_DT_25 = RATE / (A_25**2)

assert np.isclose(V_FULL, 448000.0, atol=1e-6), "Thể tích toàn bể phải là 448000 cm^3"
assert V_25 < V_FULL, "Tại t=25 phút bể chưa đầy"
assert np.isclose(V_25, 45000.0, atol=1e-6)
assert np.isclose(A_25**3, 109000.0, atol=1e-6)
assert np.isclose(
    (H_25 / 3.0) * (A0_CM**2 + A_25**2 + A0_CM * A_25),
    V_25,
    rtol=1e-12,
), "Công thức thể tích chóp cụt phải khớp V(25)"
assert np.isclose(DH_DT_25, 18.0 / (109.0 ** (2.0 / 3.0)), rtol=1e-12)
assert round(DH_DT_25, 1) == 0.8, f"Đáp số làm tròn hàng phần chục phải là 0.8, nhận {DH_DT_25}"

# Tọa độ 3D thực của bể (quy ước 1 đơn vị 3D = 30 cm)
UNIT_CM = 30.0
R0 = (A0_CM / 2.0) / UNIT_CM    # 2/3
R1 = (A1_CM / 2.0) / UNIT_CM    # 4/3
H3 = H_CM / UNIT_CM             # 4.0


def frustum_square(r: float, z: float) -> list[np.ndarray]:
    """4 đỉnh hình vuông ngang ở cao độ z: 0 sau-trái, 1 trước-trái, 2 trước-phải, 3 sau-phải."""
    return [
        np.array([-r,  r, z]),
        np.array([-r, -r, z]),
        np.array([ r, -r, z]),
        np.array([ r,  r, z]),
    ]


def r_at_cm(h_cm: float) -> float:
    a_cm = A0_CM + (A1_CM - A0_CM) * (h_cm / H_CM)
    return (a_cm / 2.0) / UNIT_CM


BOT3 = frustum_square(R0, 0.0)
TOP3 = frustum_square(R1, H3)
O_BOT3 = np.array([0.0, 0.0, 0.0])
O_TOP3 = np.array([0.0, 0.0, H3])

# Kiểm chứng vuông góc trục chóp cụt với đáy
assert abs(np.dot(O_TOP3 - O_BOT3, BOT3[2] - BOT3[1])) < 1e-12
assert abs(np.dot(O_TOP3 - O_BOT3, BOT3[3] - BOT3[2])) < 1e-12

# Kiểm chứng góc nhìn 3D không suy biến
CAM_MAIN = OrthoCamera3D(origin=(-0.15, 0.72, 0.0), scale=0.86, azim=-58 * DEGREES, elev=24 * DEGREES)
_all8 = [CAM_MAIN.p(*q) for q in (BOT3 + TOP3)]
for _i in range(8):
    for _j in range(_i + 1, 8):
        _d = np.linalg.norm(_all8[_i] - _all8[_j])
        assert _d > 0.60, f"Đỉnh {_i} và {_j} quá gần nhau trên ảnh 2D ({_d:.3f})"

# Mặt cắt 2D qua trục (hình thang cân tỷ lệ đúng 40 : 80 : 120)
# Đáy dưới rộng 1.40, đáy trên rộng 2.80, cao 3.60 (tỉ lệ 40:80:120 -> 1.40:2.80:4.20? Dùng 1.20:2.40:3.60 = ĐÚNG 1:2:3!)
SEC_SCALE = 0.030  # 1 cm -> 0.030 đơn vị Manim => 40->1.20, 80->2.40, 120->3.60 (TỶ LỆ CHÍNH XÁC 100%!)
SEC_CX = -0.35
SEC_Y0 = 0.65
SEC_H = H_CM * SEC_SCALE            # 3.60
SEC_W0 = A0_CM * SEC_SCALE          # 1.20
SEC_W1 = A1_CM * SEC_SCALE          # 2.40

S2_BL = np.array([SEC_CX - SEC_W0 / 2, SEC_Y0, 0.0])
S2_BR = np.array([SEC_CX + SEC_W0 / 2, SEC_Y0, 0.0])
S2_TL = np.array([SEC_CX - SEC_W1 / 2, SEC_Y0 + SEC_H, 0.0])
S2_TR = np.array([SEC_CX + SEC_W1 / 2, SEC_Y0 + SEC_H, 0.0])
S2_HR = np.array([SEC_CX + SEC_W0 / 2, SEC_Y0 + SEC_H, 0.0])  # chân đường cao từ đỉnh đáy dưới lên đáy trên

assert np.isclose(np.linalg.norm(S2_BR - S2_BL) / np.linalg.norm(S2_TR - S2_TL), 40.0 / 80.0)
assert np.isclose(SEC_H / np.linalg.norm(S2_BR - S2_BL), 120.0 / 40.0)


def sec_water_pts(h_cm: float):
    y = SEC_Y0 + h_cm * SEC_SCALE
    w = (A0_CM + (A1_CM - A0_CM) * (h_cm / H_CM)) * SEC_SCALE
    wl = np.array([SEC_CX - w / 2, y, 0.0])
    wr = np.array([SEC_CX + w / 2, y, 0.0])
    wm = np.array([SEC_CX + SEC_W0 / 2, y, 0.0])
    return wl, wr, wm


# --------------------------------------------------------------------------- #
# 2. Đề bài nguyên văn & Lời thoại 6 hồi (build.py tự kiểm lint Hồi 1)
# --------------------------------------------------------------------------- #
DE_BAI = (
    "Một bể nước có dạng hình chóp cụt tứ giác đều có đáy dưới nhỏ hơn là hình vuông có cạnh bằng bốn mươi xăng-ti-mét, "
    "đáy trên có độ dài cạnh bằng tám mươi xăng-ti-mét và chiều cao bể nước bằng một trăm hai mươi xăng-ti-mét. "
    "Ban đầu bể không có nước, người ta bơm nước vào bể với tốc độ một nghìn tám trăm xăng-ti-mét khối trên phút. "
    "Hỏi ở thời điểm hai mươi lăm phút kể từ lúc bắt đầu bơm thì tốc độ dâng lên của mực nước là bao nhiêu? "
    "Đơn vị xăng-ti-mét trên phút và kết quả làm tròn đến hàng phần chục."
)

SEGMENTS = [
    # Hồi 1 - Hook & đọc nguyên văn toàn bộ đề
    ("s1_0", "Bơm nước đều vào bể chóp cụt, mực nước càng lên càng dâng chậm lại."),
    ("s1_1", "Đề ngắn và thực tế, mình cùng đọc kỹ từng dữ kiện nhé."),
    (
        "s1_2",
        "Câu một. Một bể nước có dạng hình chóp cụt tứ giác đều có đáy dưới nhỏ hơn là hình vuông có cạnh bằng bốn mươi xăng-ti-mét, "
        "đáy trên có độ dài cạnh bằng tám mươi xăng-ti-mét và chiều cao bể nước bằng một trăm hai mươi xăng-ti-mét.",
    ),
    (
        "s1_3",
        "Ban đầu bể không có nước, người ta bơm nước vào bể với tốc độ một nghìn tám trăm xăng-ti-mét khối trên phút.",
    ),
    (
        "s1_4",
        "Hỏi ở thời điểm hai mươi lăm phút kể từ lúc bắt đầu bơm thì tốc độ dâng lên của mực nước là bao nhiêu? "
        "Đơn vị xăng-ti-mét trên phút và kết quả làm tròn đến hàng phần chục.",
    ),

    # Hồi 2 - Tóm tắt đề & dựng hình 3D
    (
        "s2_1",
        "Tóm tắt lại, bể nước có dạng hình chóp cụt tứ giác đều: "
        "đáy dưới là hình vuông cạnh bốn mươi xăng-ti-mét, đáy trên cạnh tám mươi xăng-ti-mét, chiều cao một trăm hai mươi xăng-ti-mét.",
    ),
    (
        "s2_2",
        "Nước được bơm vào bể trống với tốc độ không đổi là một nghìn tám trăm xăng-ti-mét khối mỗi phút, "
        "tức đạo hàm của thể tích theo thời gian luôn bằng một nghìn tám trăm.",
    ),
    (
        "s2_3",
        "Ta cần tính tốc độ dâng lên của mực nước, tức h phẩy tại thời điểm t bằng hai mươi lăm phút.",
    ),

    # Hồi 3 - Bước 1: Mặt cắt 2D & tìm cạnh mặt thoáng a(h)
    (
        "s3_1",
        "Bước một, tìm cạnh mặt thoáng theo chiều cao mực nước. "
        "Cắt bể bởi mặt phẳng đi qua trục, ta thu được một hình thang cân đáy nhỏ bốn mươi, đáy lớn tám mươi và cao một trăm hai mươi.",
    ),
    (
        "s3_2",
        "Kẻ đường cao dọc theo cạnh đáy dưới, phần mở rộng về mỗi bên ở miệng bể là tám mươi trừ bốn mươi chia hai bằng hai mươi xăng-ti-mét.",
    ),
    (
        "s3_3",
        "Khi mực nước cao h, theo định lí Ta-lét, phần nhô ra mỗi bên tỉ lệ thuận với h, "
        "nên cạnh mặt thoáng hình vuông là a bằng bốn mươi cộng tám mươi trừ bốn mươi chia một trăm hai mươi nhân h, rút gọn bằng bốn mươi cộng h phần ba.",
    ),

    # Hồi 3 - Bước 2: Lập công thức thể tích nước V(h)
    (
        "s3_4",
        "Bước hai, lập công thức thể tích nước theo chiều cao h. "
        "Khối nước trong bể cũng là một hình chóp cụt tứ giác đều cao h, hai đáy là hai hình vuông cạnh bốn mươi và a.",
    ),
    (
        "s3_5",
        "Áp dụng công thức thể tích hình chóp cụt: V bằng h phần ba nhân với tổng bốn mươi bình phương cộng a bình phương cộng bốn mươi a.",
    ),
    (
        "s3_6",
        "Từ a bằng bốn mươi cộng h phần ba, rút ra h bằng ba lần a trừ bốn mươi. "
        "Thay vào V, ta khử được số ba và gặp ngay hằng đẳng thức hiệu hai lập phương, nên V bằng a mũ ba trừ bốn mươi mũ ba, tức a mũ ba trừ sáu mươi bốn nghìn.",
    ),

    # Hồi 4 - Bước 3: Tính a tại t = 25 phút & đạo hàm tìm h'(25)
    (
        "s4_1",
        "Bước ba, tính tốc độ dâng mực nước tại t bằng hai mươi lăm phút. "
        "Sau hai mươi lăm phút, thể tích nước đã bơm là một nghìn tám trăm nhân hai mươi lăm bằng bốn mươi lăm nghìn xăng-ti-mét khối.",
    ),
    (
        "s4_2",
        "Thay vào công thức V bằng a mũ ba trừ sáu mươi bốn nghìn, "
        "ta được a mũ ba bằng một trăm lẻ chín nghìn, suy ra cạnh mặt thoáng a bằng mười nhân căn bậc ba của một trăm lẻ chín, xấp xỉ bốn mươi bảy phẩy tám xăng-ti-mét.",
    ),
    (
        "s4_3",
        "Bây giờ lấy đạo hàm hai vế của V bằng mở ngoặc bốn mươi cộng h phần ba đóng ngoặc mũ ba trừ sáu mươi bốn nghìn theo thời gian t. "
        "Ta thu được V phẩy bằng ba nhân bình phương của a nhân một phần ba h phẩy, rút gọn chính là a bình phương nhân h phẩy.",
    ),
    (
        "s4_4",
        "Thay V phẩy bằng một nghìn tám trăm và a bằng mười căn bậc ba của một trăm lẻ chín, "
        "ta có h phẩy tại hai mươi lăm bằng mười tám chia một trăm lẻ chín mũ hai phần ba, xấp xỉ không phẩy bảy tám chín, làm tròn đến hàng phần chục là không phẩy tám xăng-ti-mét trên phút.",
    ),

    # Hồi 5 - Tổng kết khung tư duy
    (
        "s5_1",
        "Tổng kết cách giải nhanh cho mọi bài toán bơm nước vào bể hình chóp cụt hoặc nón cụt.",
    ),
    (
        "s5_2",
        "Một, cắt dọc qua trục dùng Ta-lét tìm kích thước mặt thoáng theo h. "
        "Hai, dùng trực tiếp hệ thức vật lí đạo hàm thể tích bằng diện tích mặt thoáng nhân tốc độ dâng h phẩy. "
        "Ba, từ thể tích tại thời điểm t suy ra diện tích mặt thoáng rồi chia ra h phẩy.",
    ),

    # Hồi 6 - Chốt đáp số & CTA
    (
        "s6_1",
        "Đáp số: tốc độ dâng lên của mực nước xấp xỉ không phẩy tám xăng-ti-mét trên phút. "
        "Hãy theo dõi kênh Ga Toán Học để luyện thêm nhiều bài toán thực tế cấp ba nhé.",
    ),
]

INK = TEXT_MAIN
TEXT_SZ = 26


def T(s, c=INK):
    return ("t", s, c)


def M_(s, c=INK):
    return ("m", s, c)


def row(*parts, size=TEXT_SZ):
    return make_inline_row(list(parts), text_size=size)


# --------------------------------------------------------------------------- #
# 3. Dựng bể chóp cụt 3D thực qua OrthoCamera3D (khuất/liền chính xác)
# --------------------------------------------------------------------------- #
FRUSTUM_CENTROID = np.mean(BOT3 + TOP3, axis=0)
FRUSTUM_FACES = {
    "bot": [BOT3[0], BOT3[3], BOT3[2], BOT3[1]],
    "top": [TOP3[0], TOP3[1], TOP3[2], TOP3[3]],
    "f01": [BOT3[0], BOT3[1], TOP3[1], TOP3[0]],
    "f12": [BOT3[1], BOT3[2], TOP3[2], TOP3[1]],
    "f23": [BOT3[2], BOT3[3], TOP3[3], TOP3[2]],
    "f30": [BOT3[3], BOT3[0], TOP3[0], TOP3[3]],
}
FRUSTUM_EDGES = [
    ((BOT3[0], BOT3[1]), ("bot", "f01")),
    ((BOT3[1], BOT3[2]), ("bot", "f12")),
    ((BOT3[2], BOT3[3]), ("bot", "f23")),
    ((BOT3[3], BOT3[0]), ("bot", "f30")),
    ((TOP3[0], TOP3[1]), ("top", "f01")),
    ((TOP3[1], TOP3[2]), ("top", "f12")),
    ((TOP3[2], TOP3[3]), ("top", "f23")),
    ((TOP3[3], TOP3[0]), ("top", "f30")),
    ((BOT3[0], TOP3[0]), ("f01", "f30")),
    ((BOT3[1], TOP3[1]), ("f01", "f12")),
    ((BOT3[2], TOP3[2]), ("f12", "f23")),
    ((BOT3[3], TOP3[3]), ("f23", "f30")),
]


def _fvis(cam: OrthoCamera3D, verts) -> bool:
    n = np.cross(verts[1] - verts[0], verts[2] - verts[0])
    fc = np.mean(verts, axis=0)
    if np.dot(n, fc - FRUSTUM_CENTROID) < 0:
        n = -n
    return float(np.dot(n, cam.view_dir)) > 0.0


def build_frustum_3d(
    cam: OrthoCamera3D,
    h_cm: float = H_25,
    show_axis: bool = False,
    show_dims: bool = False,
    show_vel_arrow: bool = False,
    edge_scale: float = 1.0,
) -> VGroup:
    """Dựng bể chóp cụt tứ giác đều 3D + khối nước ở độ cao h_cm."""
    g = VGroup()
    g.add(cam.shadow(BOT3, opacity=0.07))

    vis = {k: _fvis(cam, vs) for k, vs in FRUSTUM_FACES.items()}

    # Mặt kính mờ của bể (mặt xa vẽ trước)
    shell_items = []
    for k in ("f01", "f30", "f12", "f23"):
        op = 0.07 if vis[k] else 0.03
        shell_items.append((FRUSTUM_FACES[k], cam.face(FRUSTUM_FACES[k], TEXT_SUB, op)))
    g.add(cam.depth_sort(shell_items))

    # Khối nước từ z=0 tới z=h_cm/UNIT_CM
    if h_cm > 0.5:
        zw = h_cm / UNIT_CM
        rw = r_at_cm(h_cm)
        wat = frustum_square(rw, zw)
        w_faces = [
            ([BOT3[0], BOT3[1], wat[1], wat[0]], 0.16),
            ([BOT3[3], BOT3[0], wat[0], wat[3]], 0.16),
            ([BOT3[1], BOT3[2], wat[2], wat[1]], 0.34),
            ([BOT3[2], BOT3[3], wat[3], wat[2]], 0.28),
            (wat, 0.44),
        ]
        g.add(cam.depth_sort([(pts, cam.face(pts, BLUE_FILL, op)) for pts, op in w_faces]))
        # Đường viền mặt thoáng: 2 cạnh sau đứt, 2 cạnh trước liền
        for (i, j), hid in (((0, 1), True), ((3, 0), True), ((1, 2), False), ((2, 3), False)):
            e = cam.edge(wat[i], wat[j], color=BLUE, hidden=hid)
            e.set_stroke(width=(2.0 if hid else 2.8) * edge_scale)
            g.add(e)
        # Gợn sóng nhẹ trên mặt thoáng
        c_mid = np.array([0.0, 0.0, zw])
        for dy, dx in ((0.18 * rw, 0.42 * rw), (-0.18 * rw, 0.36 * rw)):
            p_l = cam.p(-dx, dy, zw)
            p_m = cam.p(0.0, dy + 0.06 * rw, zw)
            p_r = cam.p(dx, dy, zw)
            wave = VMobject(color=BLUE, stroke_width=1.8 * edge_scale, stroke_opacity=0.65)
            wave.set_points_smoothly([p_l, p_m, p_r])
            g.add(wave)

        if show_vel_arrow:
            p0 = cam.p(*c_mid)
            p1 = cam.p(0.0, 0.0, zw + 1.05)
            arr = Arrow(p0, p1, buff=0, color=ORANGE, stroke_width=4.2 * edge_scale, tip_length=0.22)
            g.add(arr)

    # 12 cạnh bể chóp cụt (nét khuất tự tính theo pháp tuyến mặt)
    for (u, v), (f1, f2) in FRUSTUM_EDGES:
        hid = not (vis[f1] or vis[f2])
        e = cam.edge(u, v, color=INK, hidden=hid)
        e.set_stroke(width=e.get_stroke_width() * edge_scale)
        g.add(e)

    # Trục chiều cao OO' + ký hiệu góc vuông 3D chuẩn phối cảnh
    if show_axis:
        axis_line = cam.edge(O_BOT3, O_TOP3, color=TEXT_SUB, hidden=True)
        axis_line.set_stroke(width=1.9 * edge_scale)
        ra = right_angle_3d(cam, O_BOT3, np.array([1.0, 0.0, 0.0]), np.array([0.0, 0.0, 1.0]),
                            size=0.26, color=TEXT_SUB, stroke_width=2.0 * edge_scale)
        g.add(axis_line, ra)

    # Kích thước 40 cm, 80 cm, 120 cm, h trên hình 3D
    if show_dims:
        # Cạnh đáy dưới 40 cm (dọc cạnh trước-trái -> trước-phải)
        p_b1, p_b2 = cam.p(*BOT3[1]), cam.p(*BOT3[2])
        d_b = (p_b2 - p_b1) / np.linalg.norm(p_b2 - p_b1)
        n_b = np.array([d_b[1], -d_b[0], 0.0])  # hướng ra ngoài xuống dưới
        lab_40 = MathTex(r"40\;\mathrm{cm}", font_size=26, color=INK).move_to(0.5 * (p_b1 + p_b2) + n_b * 0.34)
        bg_40 = BackgroundRectangle(lab_40, color=BG, fill_opacity=0.88, buff=0.04)

        # Cạnh đáy trên 80 cm (dọc cạnh sau-trái -> sau-phải ở trên cùng)
        p_t0, p_t3 = cam.p(*TOP3[0]), cam.p(*TOP3[3])
        d_t = (p_t3 - p_t0) / np.linalg.norm(p_t3 - p_t0)
        n_t = np.array([-d_t[1], d_t[0], 0.0])  # hướng lên trên
        lab_80 = MathTex(r"80\;\mathrm{cm}", font_size=26, color=INK).move_to(0.5 * (p_t0 + p_t3) + n_t * 0.32)
        bg_80 = BackgroundRectangle(lab_80, color=BG, fill_opacity=0.88, buff=0.04)

        # Chiều cao 120 cm (gióng bên phải bể)
        x_dim = max(cam.p(*TOP3[2])[0], cam.p(*TOP3[3])[0]) + 0.58
        y_bot_d = cam.p(0, 0, 0)[1]
        y_top_d = cam.p(0, 0, H3)[1]
        h_brace = DoubleArrow([x_dim, y_bot_d, 0], [x_dim, y_top_d, 0], buff=0, color=TEXT_SUB,
                              stroke_width=2.0, tip_length=0.14)
        ext_top = DashedLine(cam.p(*TOP3[3]), [x_dim + 0.08, y_top_d, 0], color=TEXT_SUB,
                             stroke_width=1.4, stroke_opacity=0.6, dash_length=0.08)
        ext_bot = DashedLine(cam.p(*BOT3[3]), [x_dim + 0.08, y_bot_d, 0], color=TEXT_SUB,
                             stroke_width=1.4, stroke_opacity=0.6, dash_length=0.08)
        lab_120 = MathTex(r"120\;\mathrm{cm}", font_size=26, color=TEXT_SUB).next_to(h_brace, RIGHT, buff=0.14)
        bg_120 = BackgroundRectangle(lab_120, color=BG, fill_opacity=0.88, buff=0.04)

        # Chiều cao mực nước h (gióng bên trái bể)
        zw = h_cm / UNIT_CM
        x_h = min(cam.p(*TOP3[0])[0], cam.p(*TOP3[1])[0]) - 0.35
        y_w_d = cam.p(0, 0, zw)[1]
        w_brace = DoubleArrow([x_h, y_bot_d, 0], [x_h, y_w_d, 0], buff=0, color=BLUE,
                              stroke_width=2.2, tip_length=0.13)
        lab_h = MathTex(r"h", font_size=28, color=BLUE).next_to(w_brace, LEFT, buff=0.12)
        bg_h = BackgroundRectangle(lab_h, color=BG, fill_opacity=0.88, buff=0.04)

        g.add(bg_40, lab_40, bg_80, lab_80, ext_top, ext_bot, h_brace, bg_120, lab_120, w_brace, bg_h, lab_h)
    return g


class BeNuocChopCutTocDoScene(StudioMathScene):
    def page(self, paragraphs, gaps):
        top = Z2_STAGE[1] - 0.16
        for para, gap in zip(paragraphs, gaps):
            para.shift([0, top - para.get_top()[1], 0])
            top = para.get_bottom()[1] - gap
        return VGroup(*paragraphs)

    @staticmethod
    def focus(page, keep):
        return AnimationGroup(*[
            para.animate.set_opacity(1.0 if any(para is k for k in keep) else 0.28)
            for para in page
        ])

    # ------------------------------------------------------------------ #
    # Cảnh mở đầu: Bể chóp cụt 3D đang bơm nước rồi khựng ở t = 25 phút
    # ------------------------------------------------------------------ #
    def cold_open(self):
        cam_hook = OrthoCamera3D(origin=(0.0, 0.95, 0.0), scale=0.90, azim=-58 * DEGREES, elev=24 * DEGREES)
        h_tr = ValueTracker(2.0)

        def make_hook():
            return build_frustum_3d(
                cam_hook, h_cm=h_tr.get_value(), show_axis=False, show_dims=False, show_vel_arrow=True,
            )

        tank_anim = always_redraw(make_hook)
        self.assert_layout_safe(make_hook(), "vung2", "hook_tank")
        self.add(tank_anim)

        q_arrow = MathTex(r"\boldsymbol{v = \;?}", font_size=38, color=ORANGE)
        q_arrow.move_to(cam_hook.p(0.0, 0.0, H_25 / UNIT_CM + 1.38))
        bg_qa = BackgroundRectangle(q_arrow, color=BG, fill_opacity=0.9, buff=0.05)
        q_badge = VGroup(bg_qa, q_arrow)

        hook_q = make_inline_row(
            [T("Tốc độ dâng lúc"), M_(r"\boldsymbol{t = 25}", ORANGE), T("phút?")],
            text_size=36, weight=BOLD, buff=0.14,
        )
        if hook_q.width > MAX_ROW_W:
            hook_q.scale_to_fit_width(MAX_ROW_W)
        hook_q.move_to([0, -1.95, 0])
        sub = make_inline_row(
            [T("Chóp cụt tứ giác đều · Tốc độ thay đổi.", TEXT_SUB)],
            text_size=25,
        )
        sub.next_to(hook_q, DOWN, buff=0.34)
        self.assert_layout_safe(VGroup(hook_q, sub), "vung3", "hook_text")

        self.speak(
            "s1_0",
            Succession(
                h_tr.animate.set_value(H_25).set_run_time(1.55),
                AnimationGroup(FadeIn(q_badge, scale=1.2), smooth_write(hook_q), smooth_reveal(sub), run_time=0.95),
            ),
            pause=0.32,
            max_anim=2.6,
        )
        self.mark_qa("hoi1_hook")

        static_tank = build_frustum_3d(cam_hook, h_cm=H_25, show_axis=False, show_dims=False, show_vel_arrow=False)
        self.remove(tank_anim)
        self.add(static_tank)
        return VGroup(static_tank, q_badge), VGroup(hook_q, sub)

    # ------------------------------------------------------------------ #
    # Dựng mặt cắt 2D qua trục (hình thang cân tỷ lệ thực 1:2:3)
    # ------------------------------------------------------------------ #
    def build_section_2d(self, h_cm: float, show_right_tri: bool = True, show_a_label: bool = True,
                         a_tex: str = "a(h)", show_vel: bool = False):
        wl, wr, wm = sec_water_pts(h_cm)
        # Miền nước hình thang cân tô xanh
        water_poly = Polygon(S2_BL, S2_BR, wr, wl, fill_color=BLUE_FILL, fill_opacity=0.45, stroke_width=0)
        # Khung bể hình thang cân
        tank_poly = Polygon(S2_BL, S2_BR, S2_TR, S2_TL, color=INK, stroke_width=3.2, fill_opacity=0)
        # Đường mặt thoáng nổi bật màu cam
        surf_line = Line(wl, wr, color=ORANGE, stroke_width=3.6)

        g = VGroup(water_poly, tank_poly, surf_line)

        # Đường cao kẻ từ góc đáy dưới bên phải lên đáy trên (tạo tam giác vuông 20 - 120)
        if show_right_tri:
            alt_line = DashedLine(S2_BR, S2_HR, color=TEXT_SUB, stroke_width=2.2, dash_length=0.11, dashed_ratio=0.58)
            ra_top = studio_right_angle(Line(S2_HR, S2_BR), Line(S2_HR, S2_TR), length=0.22, color=TEXT_SUB)
            ra_mid = studio_right_angle(Line(wm, S2_BR), Line(wm, wr), length=0.18, color=ORANGE)
            # Nhãn phần nhô ra 20 cm ở miệng trên
            b_20 = dimension_brace(S2_HR, S2_TR, r"20", offset=0.28, color=TEAL, font_size=24)
            g.add(alt_line, ra_top, ra_mid, b_20)

        # Kích thước 40 cm (đáy dưới), 80 cm (đáy trên), 120 cm (bên phải), h (bên trái)
        b_40 = dimension_brace(S2_BL, S2_BR, r"40\;\mathrm{cm}", offset=-0.42, color=INK, font_size=26)
        b_80 = dimension_brace(S2_TL, S2_TR, r"80\;\mathrm{cm}", offset=0.68 if show_right_tri else 0.36, color=INK, font_size=26)
        b_120 = dimension_brace(
            np.array([S2_TR[0], SEC_Y0, 0.0]),
            S2_TR,
            r"120\;\mathrm{cm}",
            offset=-0.52,
            color=TEXT_SUB,
            font_size=25,
        )
        # Gióng ngang phụ đáy dưới sang phải cho brace 120 cm
        ext_b = DashedLine(S2_BR, np.array([S2_TR[0] + 0.56, SEC_Y0, 0.0]),
                           color=TEXT_SUB, stroke_width=1.4, stroke_opacity=0.55, dash_length=0.08)

        # Chiều cao mực nước h bên trái
        x_h = S2_TL[0] - 0.36
        h_arr = DoubleArrow([x_h, SEC_Y0, 0], [x_h, wl[1], 0], buff=0, color=BLUE, stroke_width=2.2, tip_length=0.13)
        ext_hl = DashedLine(S2_BL, [x_h - 0.06, SEC_Y0, 0], color=BLUE, stroke_width=1.4, stroke_opacity=0.6, dash_length=0.08)
        ext_hw = DashedLine(wl, [x_h - 0.06, wl[1], 0], color=BLUE, stroke_width=1.4, stroke_opacity=0.6, dash_length=0.08)
        h_lab = MathTex(r"h", font_size=28, color=BLUE).next_to(h_arr, LEFT, buff=0.12)
        bg_h = BackgroundRectangle(h_lab, color=BG, fill_opacity=0.88, buff=0.04)
        g.add(ext_b, b_40, b_80, b_120, ext_hl, ext_hw, h_arr, bg_h, h_lab)

        if show_a_label:
            lab_a = MathTex(a_tex, font_size=26, color=ORANGE)
            lab_a.move_to(0.5 * (wl + wr) + UP * 0.44)
            bg_a = BackgroundRectangle(lab_a, color=BG, fill_opacity=0.88, buff=0.04)
            g.add(bg_a, lab_a)

        if show_vel:
            mid_w = 0.5 * (wl + wr)
            v_arr = Arrow(mid_w, mid_w + UP * 0.92, buff=0, color=PURPLE, stroke_width=3.8, tip_length=0.18)
            v_lab = MathTex(r"h'(25)", font_size=26, color=PURPLE).next_to(v_arr, UP, buff=0.10)
            bg_v = BackgroundRectangle(v_lab, color=BG, fill_opacity=0.88, buff=0.04)
            g.add(v_arr, bg_v, v_lab)
        return g

    # ------------------------------------------------------------------ #
    # Luồng 6 hồi chính
    # ------------------------------------------------------------------ #
    def construct(self):
        # ================= HỒI 1: HOOK & ĐỌC NGUYÊN VĂN ĐỀ =================
        mini_grp, hook_text = self.cold_open()
        title = make_title("Bể nước hình chóp cụt")
        step = make_step_label("Đề bài · Câu 1")

        # Thu nhỏ bể nước lên góc phải header (kiểm tra tự động không đè tiêu đề & huy hiệu)
        mini_tank = mini_grp[0]
        mini_q = mini_grp[1]
        mini_target = mini_tank.copy().scale(0.74 / mini_tank.height).move_to([3.32, 6.46, 0])
        if (
            mini_target.get_left()[0] > title[0].get_right()[0] + 0.16
            and mini_target.get_top()[1] < self.watermark.get_bottom()[1] - 0.08
        ):
            mini_anim = AnimationGroup(FadeOut(mini_q), Transform(mini_tank, mini_target))
            has_mini = True
        else:
            mini_anim = FadeOut(mini_grp, shift=UP * 0.2)
            has_mini = False

        self.speak(
            "s1_1",
            FadeOut(hook_text, shift=DOWN * 0.2),
            mini_anim,
            smooth_write(title),
            smooth_reveal(step),
            pause=0.32,
            max_anim=1.8,
        )

        def new_step(text):
            nonlocal step
            old, step = step, make_step_label(text)
            if step.get_right()[0] > self.watermark.get_left()[0] - 0.14:
                raise ValueError(f"Nhãn bước '{text}' chạm huy hiệu góc trên phải")
            return AnimationGroup(FadeOut(old, shift=UP * 0.08), smooth_reveal(step))

        sz, pt = 27, 0.56
        p1 = make_paragraph(
            [
                ("b", "Câu 1."),
                T("Một bể nước có dạng hình chóp cụt tứ giác đều có đáy dưới nhỏ hơn là hình vuông có cạnh bằng"),
                M_(r"40\;\mathrm{cm},"),
                T("đáy trên có độ dài cạnh bằng"),
                M_(r"80\;\mathrm{cm}"),
                T("và chiều cao bể nước bằng"),
                M_(r"120\;\mathrm{cm}."),
            ],
            text_size=sz, pitch=pt,
        )
        p2 = make_paragraph(
            [
                T("Ban đầu bể không có nước, người ta bơm nước vào bể với tốc độ"),
                M_(r"1800\;\mathrm{cm}^3"),
                T("/phút."),
            ],
            text_size=sz, pitch=pt,
        )
        p3 = make_paragraph(
            [
                T("Hỏi ở thời điểm"),
                M_("25"),
                T("phút kể từ lúc bắt đầu bơm thì tốc độ dâng lên của mực nước là bao nhiêu?"),
                T("(đơn vị cm/phút và kết quả làm tròn đến hàng phần chục)."),
            ],
            text_size=sz, pitch=pt,
        )
        page1 = self.page([p1, p2, p3], [0.38, 0.38, 0.0])
        page1.shift(DOWN * 0.45)
        self.assert_layout_safe(page1, "vung2_3", "de_bai")

        self.speak(
            "s1_2",
            Succession(
                Write(page1, lag_ratio=0.04, run_time=2.2),
                self.focus(page1, [p1]).set_run_time(0.35),
            ),
            pause=0.32,
            max_anim=2.6,
        )
        self.speak("s1_3", self.focus(page1, [p2]), pause=0.32)
        self.speak("s1_4", self.focus(page1, [p3]), pause=0.72)
        self.mark_qa("hoi1_de_bai")

        # ================= HỒI 2: TÓM TẮT & DỰNG HÌNH 3D =================
        H_DEMO = 52.0  # mực nước tổng quát h (dùng chung cho hình 3D Hồi 2 và mặt cắt 2D Bước 1–2)
        tank_3d = build_frustum_3d(CAM_MAIN, h_cm=H_DEMO, show_axis=True, show_dims=True, show_vel_arrow=False)
        self.assert_layout_safe(tank_3d, "vung2", "tank_3d")

        r2_1 = row(T("Chóp cụt tứ giác đều: đáy"), M_(r"40\;\mathrm{cm},"), M_(r"80\;\mathrm{cm},"), T("cao"), M_(r"120\;\mathrm{cm}."))
        r2_2 = row(T("Tốc độ bơm không đổi:"), M_(r"V'(t) = 1800\;\mathrm{cm}^3", BLUE), T("mỗi phút."))
        g2 = layout_left_column([r2_1, r2_2], top_y=-1.12, buff=0.28)
        q_box = make_box(
            row(T("Tính tốc độ dâng mực nước"), M_("h'(25)", ORANGE), T("(cm/phút)."), size=24),
            border_color=TEAL, pad_x=0.26, pad_y=0.20,
        )
        if q_box.width > MAX_ROW_W:
            q_box.scale_to_fit_width(MAX_ROW_W)
        q_box.move_to([0, g2.get_bottom()[1] - 0.85, 0])
        self.assert_layout_safe(VGroup(g2, q_box), "vung3", "tom_tat")

        hide_mini = [FadeOut(mini_tank)] if has_mini else []
        self.speak(
            "s2_1",
            FadeOut(page1, shift=UP * 0.3), *hide_mini,
            new_step("Tóm tắt đề"),
            FadeIn(tank_3d, shift=UP * 0.1),
            smooth_write(r2_1),
            max_anim=1.9,
        )
        self.speak("s2_2", smooth_write(r2_2), max_anim=1.6)
        self.speak("s2_3", FadeIn(q_box, shift=UP * 0.1), pause=0.72, max_anim=1.4)
        self.mark_qa("hoi2_tom_tat")

        # ================= HỒI 3 - BƯỚC 1: MẶT CẮT 2D & CẠNH a(h) =================
        pin = make_pin_note([M_(r"V'(t) = 1800"), T("tại"), M_("t = 25"), T("phút")])
        self.assert_layout_safe(pin, "vung2", "pin_note")

        sec_b1 = self.build_section_2d(H_DEMO, show_right_tri=True, show_a_label=True, a_tex=r"a(h)", show_vel=False)
        self.assert_layout_safe(sec_b1, "vung2", "sec_b1")

        b1_1 = row(T("Mặt cắt qua trục là hình thang cân đáy"), M_("40, 80,"), T("cao"), M_("120."))
        b1_2 = row(T("Gọi"), M_("h"), T("là chiều cao mực nước,"), M_("a", ORANGE), T("là cạnh mặt thoáng."))
        b1_3 = row(T("Phần mở rộng mỗi bên ở miệng bể:"), M_(r"\dfrac{80 - 40}{2} = 20\;\mathrm{cm}."))
        b1_4 = row(T("Theo Ta-lét:"), M_(r"a = 40 + \dfrac{80 - 40}{120}h = 40 + \dfrac{h}{3}.", ORANGE))
        g31 = layout_left_column([b1_1, b1_2, b1_3, b1_4], top_y=-1.08, buff=0.26)
        self.assert_layout_safe(g31, "vung3", "buoc1")

        self.speak(
            "s3_1",
            FadeOut(g2, shift=UP * 0.08), FadeOut(q_box, shift=UP * 0.08),
            FadeOut(tank_3d, shift=LEFT * 0.25),
            new_step("Bước 1 · Cạnh mặt thoáng"),
            FadeIn(pin),
            FadeIn(sec_b1, shift=RIGHT * 0.25),
            smooth_write(b1_1),
            max_anim=1.9,
        )
        self.speak("s3_2", smooth_write(b1_2), smooth_write(b1_3), max_anim=1.8)
        self.speak("s3_3", smooth_write(b1_4), pause=0.72, max_anim=1.8)
        self.mark_qa("hoi3_buoc1_mat_cat")

        # ================= HỒI 3 - BƯỚC 2: THỂ TÍCH NƯỚC V(h) =================
        sec_b2 = self.build_section_2d(H_DEMO, show_right_tri=False, show_a_label=True,
                                       a_tex=r"a = 40 + \frac{h}{3}", show_vel=False)
        self.assert_layout_safe(sec_b2, "vung2", "sec_b2")

        b2_1 = row(T("Khối nước là chóp cụt cao"), M_("h,"), T("hai đáy cạnh"), M_("40"), T("và"), M_("a:"))
        b2_eqs = align_equation_chain(
            [
                r"V = \dfrac{h}{3}\left(40^2 + a^2 + 40a\right)",
                r"V = \dfrac{3(a - 40)}{3}\left(a^2 + 40a + 40^2\right)",
                r"V = a^3 - 40^3 = a^3 - 64000.",
            ],
            anchor_sign="=",
            top_y=-1.72,
            buff=0.28,
            math_size=31,
            color=INK,
        )
        b2_1_grp = layout_left_column([b2_1], top_y=-1.08, buff=0.20)
        b2_note = row(T("(vì", TEXT_SUB), M_(r"a = 40 + \dfrac{h}{3} \Rightarrow h = 3(a - 40)", TEXT_SUB), T(")", TEXT_SUB), size=23)
        b2_note.move_to([LEFT_COL_X + b2_note.width / 2, b2_eqs.get_bottom()[1] - 0.44, 0])
        g32 = VGroup(b2_1_grp, b2_eqs, b2_note)
        self.assert_layout_safe(g32, "vung3", "buoc2")

        self.speak(
            "s3_4",
            FadeOut(g31, shift=UP * 0.08),
            FadeTransform(sec_b1, sec_b2),
            new_step("Bước 2 · Thể tích nước"),
            smooth_write(b2_1),
            max_anim=1.7,
        )
        self.speak("s3_5", smooth_write(b2_eqs[0]), max_anim=1.6)
        self.speak(
            "s3_6",
            LaggedStart(smooth_reveal(b2_note), smooth_write(b2_eqs[1]), smooth_write(b2_eqs[2]), lag_ratio=0.4),
            pause=0.72,
            max_anim=2.4,
        )
        self.mark_qa("hoi3_buoc2_the_tich")

        # ================= HỒI 4 - BƯỚC 3: TÍNH a(25) & ĐẠO HÀM h'(25) =================
        sec_b3 = self.build_section_2d(H_25, show_right_tri=False, show_a_label=False, show_vel=True)
        # Đặt nhãn a(25) ở khoảng trống thoáng bên trái kèm mũi tên cong chỉ vào mặt thoáng
        wl25, wr25, _ = sec_water_pts(H_25)
        lab_a25 = MathTex(r"a = 10\sqrt[3]{109}", font_size=25, color=ORANGE)
        lab_a25.move_to(np.array([S2_TL[0] - 1.15, wl25[1] + 1.18, 0.0]))
        bg_a25 = BackgroundRectangle(lab_a25, color=BG, fill_opacity=0.90, buff=0.05)
        ptr_a25 = CurvedArrow(
            lab_a25.get_bottom() + DOWN * 0.06,
            wl25 + np.array([0.08, 0.08, 0.0]),
            angle=TAU / 9,
            color=ORANGE,
            stroke_width=2.4,
            tip_length=0.14,
        )
        sec_b3.add(bg_a25, lab_a25, ptr_a25)
        self.assert_layout_safe(sec_b3, "vung2", "sec_b3")

        b3_1 = row(T("Tại"), M_("t = 25"), T("phút:"), M_(r"V = 1800 \cdot 25 = 45000\;\mathrm{cm}^3."))
        b3_2 = row(T("Suy ra"), M_(r"a^3 = 45000 + 64000 = 109000 \Rightarrow a = 10\sqrt[3]{109}.", ORANGE))
        b3_3 = row(T("Đạo hàm"), M_(r"V = \left(40 + \dfrac{h}{3}\right)^3 - 64000"), T("theo"), M_("t:"))
        b3_4 = row(M_(r"V'(t) = 3\left(40 + \dfrac{h}{3}\right)^2 \cdot \dfrac{1}{3}h'(t) = a^2 h'(t)."))
        b3_5 = row(T("Do đó"), M_(r"h'(25) = \dfrac{1800}{a^2} = \dfrac{18}{109^{2/3}} \approx 0{,}789 \approx 0{,}8.", PURPLE))
        g4 = layout_left_column([b3_1, b3_2, b3_3, b3_4, b3_5], top_y=-1.04, buff=0.22)
        self.assert_layout_safe(g4, "vung3", "buoc3")

        self.speak(
            "s4_1",
            FadeOut(g32, shift=UP * 0.08),
            FadeTransform(sec_b2, sec_b3),
            new_step("Bước 3 · Tính tốc độ dâng"),
            smooth_write(b3_1),
            max_anim=1.8,
        )
        self.speak("s4_2", smooth_write(b3_2), max_anim=1.7)
        self.speak("s4_3", smooth_write(b3_3), smooth_write(b3_4), max_anim=2.0)
        self.speak("s4_4", smooth_write(b3_5), pause=0.72, max_anim=1.8)
        self.mark_qa("hoi4_buoc3_dao_ham")

        # ================= HỒI 5: TỔNG KẾT KHUNG TƯ DUY =================
        cam_mini = OrthoCamera3D(origin=(-2.05, 1.45, 0.0), scale=0.58, azim=-58 * DEGREES, elev=24 * DEGREES)
        mini_3d = build_frustum_3d(cam_mini, h_cm=H_25, show_axis=True, show_dims=False, show_vel_arrow=True, edge_scale=0.85)
        lab_3d = row(T("Bể chóp cụt 3D", TEXT_SUB), size=23).next_to(mini_3d, DOWN, buff=0.22)
        left_recap = VGroup(mini_3d, lab_3d)

        arrow_mid = Arrow([-0.42, 2.55, 0], [0.32, 2.55, 0], buff=0, color=TEAL, stroke_width=3.6, tip_length=0.2)

        mini_2d_raw = self.build_section_2d(H_25, show_right_tri=False, show_a_label=False, show_vel=True)
        mini_2d = mini_2d_raw.scale(0.50).move_to([2.00, 2.55, 0])
        lab_2d = row(T("Mặt cắt 2D", BLUE), size=23).next_to(mini_2d, DOWN, buff=0.22)
        lab_2d.shift([0, lab_3d.get_center()[1] - lab_2d.get_center()[1], 0])
        right_recap = VGroup(mini_2d, lab_2d)

        recap_stage = VGroup(left_recap, arrow_mid, right_recap)
        self.assert_layout_safe(recap_stage, "vung2", "recap_stage")

        k1 = row(M_("1.", BLUE), T("Dựng mặt cắt qua trục, dùng Ta-lét tìm cạnh"), M_("a"), T("theo"), M_("h."))
        k2 = row(M_("2.", ORANGE), T("Viết"), M_("V(h)"), T("và đạo hàm hai vế:"), M_(r"V'(t) = S(h)\cdot h'(t).", ORANGE))
        k3 = row(M_("3.", PURPLE), T("Tìm"), M_("S(h)"), T("tại thời điểm"), M_("t,"), T("rồi tính"), M_(r"h'(t) = V'(t)/S(h)."))
        g5 = layout_left_column([k1, k2, k3], top_y=-1.25, buff=0.38)
        self.assert_layout_safe(g5, "vung3", "tong_ket")

        self.speak(
            "s5_1",
            FadeOut(g4, shift=UP * 0.08),
            FadeOut(sec_b3, shift=UP * 0.15),
            FadeOut(pin),
            new_step("Tổng kết · Ba bước giải"),
            FadeIn(recap_stage, shift=UP * 0.1),
            max_anim=1.6,
        )
        self.speak(
            "s5_2",
            LaggedStart(smooth_write(k1), smooth_write(k2), smooth_write(k3), lag_ratio=0.45),
            pause=0.72,
            max_anim=2.4,
        )
        self.mark_qa("hoi5_tong_ket")

        # ================= HỒI 6: CHỐT ĐÁP ÁN & CTA =================
        ans_content = VGroup(
            row(T("Đáp số:", ANS_BORDER), M_(r"h'(25) \approx 0{,}8"), T("cm/phút.")),
        )
        ans_box = make_box(ans_content, border_color=ANS_BORDER, fill_color=ANS_BG, pad_x=0.40, pad_y=0.28)
        ans_box.move_to([0, -2.85, 0])
        cta = row(T("Theo dõi Ga Toán Học để luyện thêm toán thực tế.", TEXT_SUB), size=24).move_to([0, -6.75, 0])
        self.assert_layout_safe(ans_box, "vung3", "ans_box")
        self.assert_layout_safe(cta, "vung4", "cta")

        self.speak(
            "s6_1",
            FadeOut(g5, shift=UP * 0.08),
            new_step("Đáp số"),
            FadeIn(ans_box, shift=UP * 0.12),
            smooth_reveal(cta),
            pause=0.85,
            max_anim=1.6,
        )
        self.mark_qa("hoi6_dap_so")
