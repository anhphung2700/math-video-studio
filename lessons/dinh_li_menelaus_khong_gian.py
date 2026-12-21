from manim import *
from studio_core import *
import numpy as np

use_serif_text()

# --------------------------------------------------------------------------- #
# 1. Dựng tọa độ 3D thực (R^3) & kiểm chứng hình học 100% trước khi render
# --------------------------------------------------------------------------- #
# Hình chóp S.ABCD có đáy ABCD là hình bình hành tâm O
A3 = np.array([-2.4,  1.6, 0.0])
B3 = np.array([-1.1, -1.7, 0.0])
D3 = np.array([ 1.8,  1.6, 0.0])
C3 = B3 + D3 - A3                  # (3.1, -1.7, 0.0)
S3 = np.array([-1.1,  0.9, 4.3])

O3 = 0.5 * (A3 + C3)               # tâm hình bình hành ABCD
G3 = (A3 + B3 + C3) / 3.0          # trọng tâm tam giác ABC (thuộc BO ⊂ BD)
M3 = 0.5 * (S3 + C3)               # trung điểm SC
I3 = (S3 + A3 + C3) / 3.0          # giao điểm AM và SO (trọng tâm tam giác SAC)
K3 = S3 + (1.0 / 3.0) * (D3 - S3)  # giao điểm SD và (AGM)

# Kiểm chứng toán học tuyệt đối trong R^3
assert np.allclose(O3, 0.5 * (B3 + D3)), "O phải là trung điểm cả AC và BD"
assert np.allclose(G3, B3 + (2.0 / 3.0) * (O3 - B3)), "G phải thuộc BO với BG = 2/3 BO"
assert np.allclose(I3, S3 + (2.0 / 3.0) * (O3 - S3)), "I phải thuộc SO với SI = 2/3 SO"
assert np.allclose(I3, A3 + (2.0 / 3.0) * (M3 - A3)), "I phải thuộc AM với AI = 2/3 AM"

_n_AGM = np.cross(G3 - A3, M3 - A3)
assert np.linalg.norm(_n_AGM) > 1e-6, "A, G, M không được thẳng hàng"
assert abs(np.dot(I3 - A3, _n_AGM)) < 1e-9, "I phải thuộc mặt phẳng (AGM)"
assert abs(np.dot(K3 - A3, _n_AGM)) < 1e-9, "K phải thuộc mặt phẳng (AGM)"
assert np.linalg.norm(np.cross(I3 - G3, K3 - G3)) < 1e-9, "G, I, K phải thẳng hàng"

_KS = np.linalg.norm(K3 - S3)
_KD = np.linalg.norm(K3 - D3)
_GD = np.linalg.norm(G3 - D3)
_GO = np.linalg.norm(G3 - O3)
_IO = np.linalg.norm(I3 - O3)
_IS = np.linalg.norm(I3 - S3)
assert np.isclose(_GD / _GO, 4.0, atol=1e-9), "GD/GO phải bằng 4"
assert np.isclose(_IO / _IS, 0.5, atol=1e-9), "IO/IS phải bằng 1/2"
assert np.isclose((_KS / _KD) * (_GD / _GO) * (_IO / _IS), 1.0, atol=1e-9), "Tích Menelaus phải bằng 1"
assert np.isclose(_KS / _KD, 0.5, atol=1e-9), "KS/KD phải bằng 1/2"

PTS3 = dict(S=S3, A=A3, B=B3, C=C3, D=D3, O=O3, G=G3, M=M3, I=I3, K=K3)

# Kiểm chứng góc nhìn chuẩn không suy biến (mọi cặp điểm cách nhau > 0.48 đơn vị 2D)
CAM_MAIN = OrthoCamera3D(origin=(-0.10, 0.92, 0.0), scale=0.80, azim=-60 * DEGREES, elev=21 * DEGREES)
_proj_names = list(PTS3.keys())
for _i in range(len(_proj_names)):
    for _j in range(_i + 1, len(_proj_names)):
        _d2 = np.linalg.norm(CAM_MAIN.p(*PTS3[_proj_names[_i]]) - CAM_MAIN.p(*PTS3[_proj_names[_j]]))
        assert _d2 > 0.48, f"Hai điểm {_proj_names[_i]} và {_proj_names[_j]} quá gần nhau trên ảnh 2D ({_d2:.3f})"

# Kiểm chứng tam giác Menelaus 2D lý thuyết (Hồi 2): ABC cắt bởi cát tuyến M-P-N
M2_A = np.array([-1.25, 4.55, 0.0])
M2_B = np.array([-2.60, 1.15, 0.0])
M2_C = np.array([ 0.85, 1.15, 0.0])
# M trên AB (MA/MB = 2/3 -> M = 0.6 A + 0.4 B); P trên AC (PC/PA = 1/2 -> P = 1/3 A + 2/3 C)
M2_M = 0.60 * M2_A + 0.40 * M2_B
M2_P = (1.0 / 3.0) * M2_A + (2.0 / 3.0) * M2_C
# Giao điểm N của đường thẳng MP với đường thẳng BC (y = 1.15)
_t_n = (M2_B[1] - M2_M[1]) / (M2_P[1] - M2_M[1])
M2_N = M2_M + _t_n * (M2_P - M2_M)
_m_prod = (
    (np.linalg.norm(M2_M - M2_A) / np.linalg.norm(M2_M - M2_B))
    * (np.linalg.norm(M2_N - M2_B) / np.linalg.norm(M2_N - M2_C))
    * (np.linalg.norm(M2_P - M2_C) / np.linalg.norm(M2_P - M2_A))
)
assert np.isclose(_m_prod, 1.0, atol=1e-9), "Tam giác lý thuyết 2D phải thỏa Menelaus"

# Kiểm chứng mặt cắt 2D (SBD) ở Hồi 3-4
S2D_B = np.array([-2.80, 1.05, 0.0])
S2D_D = np.array([ 2.60, 1.05, 0.0])
S2D_O = 0.5 * (S2D_B + S2D_D)
S2D_S = np.array([-0.55, 4.62, 0.0])
S2D_G = S2D_B + (2.0 / 3.0) * (S2D_O - S2D_B)
S2D_I = S2D_S + (2.0 / 3.0) * (S2D_O - S2D_S)
S2D_K = S2D_S + (1.0 / 3.0) * (S2D_D - S2D_S)
assert np.linalg.norm(np.cross(S2D_I - S2D_G, S2D_K - S2D_G)) < 1e-9, "G, I, K trên mặt cắt 2D phải thẳng hàng"

# --------------------------------------------------------------------------- #
# 2. Đề bài & Lời thoại 6 hồi (build.py tự kiểm lint Hồi 1)
# --------------------------------------------------------------------------- #
DE_BAI = (
    "Cho hình chóp S A B C D có đáy A B C D là hình bình hành tâm O. "
    "Gọi G là trọng tâm tam giác A B C và M là trung điểm cạnh S C. "
    "Gọi K là giao điểm của đường thẳng S D và mặt phẳng A G M. "
    "Tính tỉ số K S chia K D."
)

SEGMENTS = [
    # Hồi 1 - Hook & đọc nguyên văn đề ví dụ chuẩn Toán 11 GDPT 2018
    ("s1_0", "Tỉ số hình không gian, kẻ song song dễ rối, Mê-nê-la-út hai dòng."),
    ("s1_1", "Để thấy rõ sức mạnh của định lí Mê-nê-la-út, mình cùng đọc một bài toán điển hình lớp mười một nhé."),
    ("s1_2", "Ví dụ. Cho hình chóp S A B C D có đáy A B C D là hình bình hành tâm O."),
    ("s1_3", "Gọi G là trọng tâm tam giác A B C và M là trung điểm cạnh S C."),
    ("s1_4", "Gọi K là giao điểm của đường thẳng S D và mặt phẳng A G M. Tính tỉ số K S chia K D."),

    # Hồi 2 - Lý thuyết định lí Menelaus & vị trí trong GDPT 2018
    ("s2_1", "Tóm tắt lại, trước khi giải bài toán trên, ta nắm nhanh định lí Mê-nê-la-út. "
             "Trong chương trình Toán mười một mới, định lí này không bắt buộc trong sách giáo khoa, "
             "nhưng là công cụ giải nhanh cực mạnh cho câu trắc nghiệm và trả lời ngắn."),
    ("s2_2", "Phát biểu rất gọn: cho tam giác A B C, một đường thẳng cắt ba đường thẳng A B, B C, C A "
             "lần lượt tại M, N, P không trùng đỉnh."),
    ("s2_3", "Khi ba điểm M, N, P thẳng hàng, ta luôn có tích ba tỉ số: "
             "M A trên M B, nhân N B trên N C, nhân P C trên P A bằng một."),
    ("s2_4", "Mẹo nhớ không bao giờ nhầm là đi một vòng khép kín: đỉnh, điểm chia, đỉnh. "
             "Từ A qua M đến B, qua N đến C, rồi qua P quay về A. "
             "Còn khi làm tự luận, ta có thể chứng minh lại bằng một đường kẻ song song theo Ta-lét."),

    # Hồi 3 - Bước 1: Dựng hình 3D & tìm giao điểm K
    ("s3_1", "Bước một, dựng hình không gian và tìm giao điểm K. "
             "Đáy A B C D là hình bình hành tâm O, nên O là trung điểm của hai đường chéo A C và B D."),
    ("s3_2", "G là trọng tâm tam giác A B C và B O là đường trung tuyến, "
             "nên G nằm ngay trên đoạn B O thuộc B D, với O G bằng một phần ba O B."),
    ("s3_3", "Xét mặt phẳng S A C, hai trung tuyến A M và S O cắt nhau tại I, "
             "suy ra I là trọng tâm tam giác S A C."),
    ("s3_4", "Cả G và I đều là điểm chung của hai mặt phẳng A G M và S B D. "
             "Trong mặt phẳng S B D, kéo dài G I cắt S D tại đúng giao điểm K cần tìm."),

    # Hồi 3 - Bước 2: Tách mặt cắt 2D (SBD) & tính hai tỉ số đã biết
    ("s3_5", "Bước hai, phẳng hóa bài toán. Ta tách riêng mặt phẳng S B D sang hình phẳng hai chiều "
             "để nhìn rõ tam giác S O D và cát tuyến G I K."),
    ("s3_6", "Trên đường thẳng O D: vì O B bằng O D nên G O bằng một phần ba O D. "
             "Suy ra G D bằng G O cộng O D bằng bốn phần ba O D, tức G D chia G O bằng bốn."),
    ("s3_7", "Trên cạnh S O: vì I là trọng tâm tam giác S A C, ta có I S bằng hai lần I O, "
             "suy ra I O chia I S bằng một phần hai."),

    # Hồi 4 - Bước 3: Áp dụng định lí Menelaus
    ("s4_1", "Bước ba, áp dụng định lí Mê-nê-la-út cho tam giác S O D "
             "với ba điểm thẳng hàng K, G, I nằm trên ba đường thẳng S D, D O, O S."),
    ("s4_2", "Đi theo vòng khép kín: từ S qua K đến D, qua G đến O, rồi qua I về S. "
             "Ta có K S trên K D, nhân G D trên G O, nhân I O trên I S bằng một."),
    ("s4_3", "Thay hai tỉ số vừa tính là bốn và một phần hai vào phương trình, "
             "ta được K S trên K D nhân bốn nhân một phần hai bằng một."),
    ("s4_4", "Rút gọn bốn nhân một phần hai bằng hai, suy ra K S chia K D bằng một phần hai, tức không phẩy năm."),

    # Hồi 5 - Tổng kết khung tư duy 3 bước
    ("s5_1", "Tổng kết khung tư duy ba bước dùng lại cho mọi bài tỉ số không gian lớp mười một."),
    ("s5_2", "Một, chọn mặt phẳng phụ chứa đoạn cần tính để dựng giao điểm. "
             "Hai, tách tam giác phẳng chứa cát tuyến và hai tỉ số đã biết."),
    ("s5_3", "Ba, viết tích Mê-nê-la-út theo đúng vòng khép kín đỉnh, điểm, đỉnh rồi rút ra tỉ số cần tìm."),

    # Hồi 6 - Chốt đáp số & CTA
    ("s6_1", "Đáp số: K S chia K D bằng một phần hai, hay không phẩy năm. "
             "Hãy theo dõi kênh Ga Toán Học để học thêm nhiều bài hình không gian lớp mười một nhé."),
]

INK = TEXT_MAIN
TEXT_SZ = 27


def T(s, c=INK):
    return ("t", s, c)


def M_(s, c=INK):
    return ("m", s, c)


def row(*parts, size=TEXT_SZ):
    return make_inline_row(list(parts), text_size=size)


# --------------------------------------------------------------------------- #
# 3. Hàm dựng hình chóp 3D theo camera (chuẩn khuất/liền vật lý)
# --------------------------------------------------------------------------- #
PYR_FACES = {
    "ABCD": [A3, D3, C3, B3],
    "SAB":  [S3, A3, B3],
    "SBC":  [S3, B3, C3],
    "SCD":  [S3, C3, D3],
    "SDA":  [S3, D3, A3],
}
PYR_CENTROID = (S3 + A3 + B3 + C3 + D3) / 5.0
PYR_EDGE_FACES = [
    (("A", "B"), ("ABCD", "SAB")),
    (("B", "C"), ("ABCD", "SBC")),
    (("C", "D"), ("ABCD", "SCD")),
    (("D", "A"), ("ABCD", "SDA")),
    (("S", "A"), ("SAB", "SDA")),
    (("S", "B"), ("SAB", "SBC")),
    (("S", "C"), ("SBC", "SCD")),
    (("S", "D"), ("SCD", "SDA")),
]


def face_visible(cam: OrthoCamera3D, verts) -> bool:
    n = np.cross(verts[1] - verts[0], verts[2] - verts[0])
    fc = np.mean(verts, axis=0)
    if np.dot(n, fc - PYR_CENTROID) < 0:
        n = -n
    return float(np.dot(n, cam.view_dir)) > 0.0


def build_pyramid_3d(
    cam: OrthoCamera3D,
    show_diag: bool = False,
    show_sac: bool = False,
    show_sbd: bool = False,
    show_agm: bool = False,
    show_gik: bool = False,
    show_labels: bool = True,
    show_k_qmark: bool = False,
    edge_scale: float = 1.0,
) -> VGroup:
    """Dựng khối chóp S.ABCD từ tọa độ 3D thực qua OrthoCamera3D, tự xác định nét khuất."""
    g = VGroup()
    # Bóng mờ đáy
    g.add(cam.shadow([A3, B3, C3, D3], opacity=0.07))

    # Các mặt ngoài (mặt xa vẽ trước)
    vis = {name: face_visible(cam, verts) for name, verts in PYR_FACES.items()}
    face_items = []
    for name in ("SAB", "SBC", "SCD", "SDA"):
        op = 0.09 if vis[name] else 0.04
        face_items.append((PYR_FACES[name], cam.face(PYR_FACES[name], BLUE_FILL, op)))
    g.add(cam.depth_sort(face_items))

    # Tô mặt phẳng phụ (SBD) hoặc (AGM)
    if show_sbd:
        g.add(cam.face([S3, B3, D3], BLUE_FILL, 0.24))
    if show_agm:
        # Tứ giác thiết diện/mặt cắt A-G-K-M? Chú ý A, G, M, K đồng phẳng (K trên SD, G trên BD)
        g.add(cam.face([A3, G3, K3], PURPLE_FILL, 0.30))
        g.add(cam.face([A3, M3, K3], PURPLE_FILL, 0.30))

    # 8 cạnh chính của hình chóp (ẩn nếu cả 2 mặt kề đều quay ra sau)
    for (u, v), (f1, f2) in PYR_EDGE_FACES:
        is_hidden = not (vis[f1] or vis[f2])
        e = cam.edge(PTS3[u], PTS3[v], color=INK, hidden=is_hidden)
        if edge_scale != 1.0:
            e.set_stroke(width=e.get_stroke_width() * edge_scale)
        g.add(e)

    # Đường chéo đáy & SO
    if show_diag:
        for u, v in (("A", "C"), ("B", "D")):
            e = cam.edge(PTS3[u], PTS3[v], color=TEXT_SUB, hidden=True)
            e.set_stroke(width=1.8 * edge_scale)
            g.add(e)
        so = cam.edge(S3, O3, color=BLUE if show_sbd else TEXT_SUB, hidden=True)
        so.set_stroke(width=(2.4 if show_sbd else 1.8) * edge_scale)
        g.add(so)

    # Đường AM trong (SAC)
    if show_sac:
        am = cam.edge(A3, M3, color=TEAL, hidden=True)
        am.set_stroke(width=2.3 * edge_scale)
        g.add(am)

    # Cạnh nổi bật của (AGM) & cát tuyến GIK trong (SBD)
    if show_agm:
        for u, v in (("A", "M"), ("A", "K"), ("M", "K")):
            e = cam.edge(PTS3[u], PTS3[v], color=PURPLE, hidden=(u == "A"))
            e.set_stroke(width=2.4 * edge_scale)
            g.add(e)

    if show_gik:
        gk = DashedLine(cam.p(*G3), cam.p(*K3), color=ORANGE, stroke_width=3.6 * edge_scale,
                        dash_length=0.14, dashed_ratio=0.62)
        g.add(gk)
        # Nổi bật cạnh SD (chứa K)
        sd_hi = Line(cam.p(*S3), cam.p(*D3), color=BLUE, stroke_width=3.8 * edge_scale)
        g.add(sd_hi)

    # Chấm & nhãn điểm
    if show_labels:
        def pt(name, direc, color=INK, fsz=30, bf=0.18):
            return labeled_dot(cam.p(*PTS3[name]), name, direction=direc, color=color, buff=bf, font_size=fsz)

        g.add(
            pt("S", UP, INK, 32, 0.16),
            pt("A", LEFT + UP * 0.35, INK, 30, 0.16),
            pt("B", LEFT + DOWN * 0.35, INK, 30, 0.16),
            pt("C", DOWN + RIGHT * 0.35, INK, 30, 0.16),
            pt("D", RIGHT + UP * 0.25, INK, 30, 0.16),
        )
        if show_diag:
            g.add(pt("O", DOWN + RIGHT * 0.15, INK, 28, 0.16))
            g.add(pt("G", LEFT * 0.9 + UP * 0.35, ORANGE, 28, 0.14))
        if show_sac or show_agm:
            g.add(pt("M", RIGHT + DOWN * 0.1, TEAL if not show_agm else PURPLE, 28, 0.16))
        if show_sac:
            g.add(pt("I", LEFT + UP * 0.15, ORANGE, 28, 0.15))
        if show_gik or show_agm:
            g.add(pt("K", RIGHT + UP * 0.2, PURPLE, 32, 0.18))
            if show_k_qmark:
                qm = MathTex(r"\boldsymbol{?}", font_size=40, color=PURPLE)
                qm.next_to(cam.p(*K3), RIGHT + UP * 0.8, buff=0.45)
                bg_q = BackgroundRectangle(qm, color=BG, fill_opacity=0.88, buff=0.05)
                g.add(bg_q, qm)
    return g


class DinhLiMenelausKhongGianScene(StudioMathScene):
    def page(self, paragraphs, gaps):
        top = Z2_STAGE[1] - 0.18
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
    # Cảnh mở đầu (Cold Open): Hình chóp 3D xoay nhẹ + cắt (AGM) + câu hỏi
    # ------------------------------------------------------------------ #
    def cold_open(self):
        cam_hook = OrthoCamera3D(origin=(-0.08, 1.15, 0.0), scale=0.88, azim=-68 * DEGREES, elev=21 * DEGREES)
        angle = ValueTracker(0.0)
        # Tạo sẵn nhãn 1 lần để xoay mượt, nhanh ở 60fps
        hook_specs = [
            ("S", UP, INK, 32, 0.16),
            ("A", LEFT + UP * 0.35, INK, 30, 0.16),
            ("B", LEFT + DOWN * 0.35, INK, 30, 0.16),
            ("C", DOWN + RIGHT * 0.35, INK, 30, 0.16),
            ("D", RIGHT + UP * 0.25, INK, 30, 0.16),
            ("O", DOWN + RIGHT * 0.15, INK, 28, 0.16),
            ("G", LEFT * 0.9 + UP * 0.35, ORANGE, 28, 0.14),
            ("M", RIGHT + DOWN * 0.1, PURPLE, 28, 0.16),
            ("I", LEFT + UP * 0.15, ORANGE, 28, 0.15),
            ("K", RIGHT + UP * 0.2, PURPLE, 32, 0.18),
        ]
        cached_labs = {
            name: (MathTex(name, font_size=fsz, color=col), direc, col, bf)
            for name, direc, col, fsz, bf in hook_specs
        }

        def make_hook_frame():
            c = cam_hook.rotated(delta_azim=angle.get_value())
            g = build_pyramid_3d(
                c, show_diag=True, show_sac=True, show_agm=True, show_gik=True,
                show_labels=False,
            )
            for name, (tmpl, direc, col, bf) in cached_labs.items():
                pos = c.p(*PTS3[name])
                dot = Dot(pos, radius=0.075, color=col)
                lab = tmpl.copy().next_to(dot, direc, buff=bf)
                bg = BackgroundRectangle(lab, color=BG, fill_opacity=0.88, buff=0.05)
                g.add(bg, lab, dot)
            return g

        pyr_rot = always_redraw(make_hook_frame)
        self.assert_layout_safe(make_hook_frame(), "vung2", "hook_pyr")
        self.add(pyr_rot)

        hook_q = make_inline_row(
            [T("Tính tỉ số"), M_(r"\boldsymbol{\dfrac{KS}{KD} = \;?}", PURPLE)],
            text_size=42, weight=BOLD, buff=0.20,
        )
        hook_q.move_to([0, -1.95, 0])
        sub = make_inline_row(
            [T("Toán"), M_("11", TEXT_SUB), T("GDPT", TEXT_SUB), M_("2018", TEXT_SUB), T("· Định lí Menelaus.", TEXT_SUB)],
            text_size=26,
        )
        sub[0].set_color(TEXT_SUB)
        sub.next_to(hook_q, DOWN, buff=0.36)
        self.assert_layout_safe(VGroup(hook_q, sub), "vung3", "hook_text")

        # Khựng lại tại đúng góc chuẩn CAM_MAIN (azim = -60 deg -> delta = +8 deg)
        self.speak(
            "s1_0",
            Succession(
                angle.animate.set_value(8 * DEGREES).set_run_time(1.55),
                AnimationGroup(smooth_write(hook_q), smooth_reveal(sub), run_time=0.95),
            ),
            pause=0.32,
            max_anim=2.6,
        )
        self.mark_qa("hoi1_hook")

        # Chuyển sang bản tĩnh để thu nhỏ lên header
        static_pyr = build_pyramid_3d(
            cam_hook.rotated(delta_azim=8 * DEGREES),
            show_diag=True, show_sac=True, show_agm=True, show_gik=True,
            show_labels=False,
        )
        self.remove(pyr_rot)
        self.add(static_pyr)
        return static_pyr, VGroup(hook_q, sub)

    # ------------------------------------------------------------------ #
    # Dựng hình 2D định lí Menelaus (Hồi 2)
    # ------------------------------------------------------------------ #
    def build_menelaus_2d(self):
        tri = Polygon(M2_A, M2_B, M2_C, color=BLUE, stroke_width=3.2, fill_color=BLUE_FILL, fill_opacity=0.14)
        ext_cn = DashedLine(M2_C, M2_N, color=BLUE, stroke_width=2.4, dash_length=0.14, dashed_ratio=0.58)
        # Đường thẳng cát tuyến vượt nhẹ 2 đầu M và N
        d_mn = (M2_N - M2_M) / np.linalg.norm(M2_N - M2_M)
        trans = Line(M2_M - 0.45 * d_mn, M2_N + 0.42 * d_mn, color=ORANGE, stroke_width=3.4)

        dots_v = VGroup(
            labeled_dot(M2_A, "A", UP, INK, buff=0.18, font_size=32),
            labeled_dot(M2_B, "B", DL, INK, buff=0.18, font_size=32),
            labeled_dot(M2_C, "C", DOWN, INK, buff=0.18, font_size=32),
        )
        dots_cut = VGroup(
            labeled_dot(M2_M, "M", LEFT + UP * 0.2, ORANGE, buff=0.18, font_size=32),
            labeled_dot(M2_P, "P", RIGHT + UP * 0.35, ORANGE, buff=0.18, font_size=32),
            labeled_dot(M2_N, "N", DOWN + RIGHT * 0.15, ORANGE, buff=0.18, font_size=32),
        )
        delta_lab = MathTex(r"\Delta", font_size=30, color=ORANGE).next_to(M2_N + 0.35 * d_mn, UP, buff=0.12)
        g = VGroup(tri, ext_cn, trans, dots_v, dots_cut, delta_lab)
        return g, tri, ext_cn, trans, dots_v, dots_cut, delta_lab

    # ------------------------------------------------------------------ #
    # Dựng mặt cắt 2D (SBD) phóng to (Hồi 3 Bước 2 & Hồi 4)
    # ------------------------------------------------------------------ #
    def build_section_sbd(self):
        # Toàn bộ tam giác SBD nhạt, tam giác SOD tô xanh nổi bật
        tri_sbd = Polygon(S2D_S, S2D_B, S2D_D, color=TEXT_SUB, stroke_width=2.4, fill_opacity=0)
        tri_sod = Polygon(S2D_S, S2D_O, S2D_D, color=BLUE, stroke_width=3.4, fill_color=BLUE_FILL, fill_opacity=0.18)
        # Cát tuyến G-I-K kéo dài nhẹ 2 đầu
        d_gk = (S2D_K - S2D_G) / np.linalg.norm(S2D_K - S2D_G)
        line_gik = Line(S2D_G - 0.32 * d_gk, S2D_K + 0.38 * d_gk, color=ORANGE, stroke_width=3.6)

        # Vạch trung điểm O trên BD
        tick_bo = equal_ticks(S2D_B, S2D_O, count=1, color=TEXT_SUB, length=0.14)
        tick_od = equal_ticks(S2D_O, S2D_D, count=1, color=TEXT_SUB, length=0.14)

        pts = VGroup(
            labeled_dot(S2D_S, "S", UP, INK, buff=0.15, font_size=34),
            labeled_dot(S2D_B, "B", LEFT + DOWN * 0.2, TEXT_SUB, buff=0.16, font_size=32),
            labeled_dot(S2D_O, "O", UP * 0.55 + RIGHT * 0.55, BLUE, buff=0.14, font_size=32),
            labeled_dot(S2D_D, "D", RIGHT + DOWN * 0.2, BLUE, buff=0.16, font_size=34),
            labeled_dot(S2D_G, "G", UP * 0.55 + LEFT * 0.55, ORANGE, buff=0.14, font_size=32),
            labeled_dot(S2D_I, "I", LEFT + UP * 0.2, ORANGE, buff=0.16, font_size=34),
            labeled_dot(S2D_K, "K", UR, PURPLE, buff=0.16, font_size=34),
        )

        # Nhãn tỉ số phụ rõ ràng (đặt thoáng, không đè cạnh và nhãn O, G)
        brace_go = dimension_brace(S2D_G, S2D_O, r"\frac{1}{3}a", offset=-0.56, color=ORANGE, font_size=26)
        brace_od = dimension_brace(S2D_O, S2D_D, r"a", offset=-0.56, color=BLUE, font_size=26)
        lab_si = MathTex(r"2", font_size=26, color=TEAL).move_to(0.5 * (S2D_S + S2D_I) + RIGHT * 0.28)
        lab_io = MathTex(r"1", font_size=26, color=TEAL).move_to(0.5 * (S2D_I + S2D_O) + RIGHT * 0.28)
        bg_si = BackgroundRectangle(lab_si, color=BG, fill_opacity=0.88, buff=0.04)
        bg_io = BackgroundRectangle(lab_io, color=BG, fill_opacity=0.88, buff=0.04)
        so_ratios = VGroup(bg_si, lab_si, bg_io, lab_io)

        q_sd = MathTex(r"\frac{KS}{KD} = \;?", font_size=28, color=PURPLE)
        q_sd.move_to(0.5 * (S2D_S + S2D_D) + RIGHT * 1.15 + UP * 0.55)
        bg_q = BackgroundRectangle(q_sd, color=BG, fill_opacity=0.92, buff=0.05)
        q_sd_g = VGroup(bg_q, q_sd)

        ans_sd = MathTex(r"\frac{KS}{KD} = \frac{1}{2}", font_size=28, color=TEAL)
        ans_sd.move_to(q_sd.get_center())
        bg_a = BackgroundRectangle(ans_sd, color=BG, fill_opacity=0.92, buff=0.05)
        ans_sd_g = VGroup(bg_a, ans_sd)

        base_g = VGroup(tri_sbd, tri_sod, tick_bo, tick_od, line_gik, pts)
        return base_g, tri_sod, line_gik, VGroup(brace_go, brace_od), so_ratios, q_sd_g, ans_sd_g

    # ------------------------------------------------------------------ #
    # Luồng 6 hồi chính
    # ------------------------------------------------------------------ #
    def construct(self):
        # ================= HỒI 1: HOOK & ĐỌC NGUYÊN VĂN ĐỀ =================
        mini, hook_text = self.cold_open()
        title = make_title("Định lí Menelaus không gian")
        step = make_step_label("Ví dụ · Toán 11 GDPT 2018")

        # Thu nhỏ khối chóp lên góc phải cạnh tiêu đề (không đè tiêu đề & huy hiệu)
        mini_target = mini.copy().scale(0.76 / mini.height).move_to([3.32, 6.46, 0])
        if mini_target.get_left()[0] < title[0].get_right()[0] + 0.15:
            mini_target.move_to([3.42, 6.46, 0])
        if mini_target.get_left()[0] < title[0].get_right()[0] + 0.08:
            # Nếu tiêu đề dài, bỏ mini ở header thay vì để đè
            mini_anim = FadeOut(mini, shift=UP * 0.25)
            has_mini = False
        elif mini_target.get_top()[1] > self.watermark.get_bottom()[1] - 0.06:
            mini_anim = FadeOut(mini, shift=UP * 0.25)
            has_mini = False
        else:
            mini_anim = Transform(mini, mini_target)
            has_mini = True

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

        sz, pt = 28, 0.58
        p1 = make_paragraph(
            [("b", "Ví dụ."), T("Cho hình chóp"), M_("S.ABCD"), T("có đáy"), M_("ABCD"),
             T("là hình bình hành tâm"), M_("O.")],
            text_size=sz, pitch=pt,
        )
        p2 = make_paragraph(
            [T("Gọi"), M_("G"), T("là trọng tâm tam giác"), M_("ABC"),
             T("và"), M_("M"), T("là trung điểm cạnh"), M_("SC.")],
            text_size=sz, pitch=pt,
        )
        p3 = make_paragraph(
            [T("Gọi"), M_("K"), T("là giao điểm của đường thẳng"), M_("SD"),
             T("và mặt phẳng"), M_("(AGM)."), T("Tính tỉ số"), M_(r"\dfrac{KS}{KD}.")],
            text_size=sz, pitch=pt,
        )
        page1 = self.page([p1, p2, p3], [0.42, 0.42, 0.0])
        # Đẩy gọn xuống giữa vùng 2-3 cho cân đối
        page1.shift(DOWN * 0.65)
        self.assert_layout_safe(page1, "vung2_3", "de_bai")

        self.speak(
            "s1_2",
            Succession(
                Write(page1, lag_ratio=0.04, run_time=2.0),
                self.focus(page1, [p1]).set_run_time(0.35),
            ),
            pause=0.32,
            max_anim=2.4,
        )
        self.speak("s1_3", self.focus(page1, [p2]), pause=0.32)
        self.speak("s1_4", self.focus(page1, [p3]), pause=0.72)
        self.mark_qa("hoi1_de_bai")

        # ================= HỒI 2: LÝ THUYẾT MENELAUS & GDPT 2018 =================
        m_all, m_tri, m_ext, m_trans, m_v, m_cut, m_dlab = self.build_menelaus_2d()
        self.assert_layout_safe(m_all, "vung2", "menelaus_2d")

        th1 = row(T("Cho"), M_(r"\triangle ABC,"), T("cát tuyến"), M_(r"\Delta"), T("cắt"), M_("AB, BC, CA"))
        th1b = row(T("lần lượt tại"), M_("M, N, P", ORANGE), T("(không trùng đỉnh)."))
        th2 = make_box(
            MathTex(
                r"\dfrac{MA}{MB} \cdot \dfrac{NB}{NC} \cdot \dfrac{PC}{PA} = 1",
                font_size=38, color=INK,
            ),
            border_color=TEAL, pad_x=0.32, pad_y=0.18,
        )
        th3 = row(T("Mẹo nhớ: đi vòng"), T("Đỉnh – Điểm – Đỉnh", ORANGE), T("đủ"), M_("3"), T("cạnh."))
        th4 = row(T("GDPT"), M_("2018{:}"), T("giải nhanh TN, trả lời ngắn; tự luận kẻ song song.", TEXT_SUB), size=24)

        g2_top = layout_left_column([th1, th1b], top_y=-1.08, buff=0.20)
        th2.move_to([0, g2_top.get_bottom()[1] - 0.82, 0])
        g2_bot = layout_left_column([th3, th4], top_y=th2.get_bottom()[1] - 0.34, buff=0.24)
        self.assert_layout_safe(VGroup(g2_top, th2, g2_bot), "vung3", "ly_thuyet")

        # Chấm chạy vòng khép kín A -> M -> B -> N -> C -> P -> A
        loop_pts = [M2_A, M2_M, M2_B, M2_N, M2_C, M2_P, M2_A]
        loop_path = VMobject(color=TEAL, stroke_width=4.5)
        loop_path.set_points_as_corners(loop_pts)

        hide_mini = [FadeOut(mini)] if has_mini else []
        self.speak(
            "s2_1",
            FadeOut(page1, shift=UP * 0.3), *hide_mini,
            new_step("Lý thuyết · Định lí Menelaus"),
            Create(m_tri), FadeIn(m_v),
            max_anim=1.8,
        )
        self.speak(
            "s2_2",
            Create(m_ext), Create(m_trans), FadeIn(m_cut), Write(m_dlab),
            smooth_write(th1), smooth_write(th1b),
            max_anim=2.0,
        )
        self.speak(
            "s2_3",
            Succession(
                FadeIn(th2, shift=UP * 0.1, run_time=0.85),
                pulse(th2),
            ),
            max_anim=1.6,
        )
        self.speak(
            "s2_4",
            ShowPassingFlash(loop_path, time_width=0.32, run_time=1.8),
            smooth_write(th3),
            smooth_reveal(th4),
            pause=0.72,
            max_anim=2.2,
        )
        self.mark_qa("hoi2_ly_thuyet_menelaus")

        # ================= HỒI 3 - BƯỚC 1: DỰNG HÌNH 3D & TÌM K =================
        pin = make_pin_note([M_("K = SD \\cap (AGM),"), T("tính"), M_(r"KS / KD")])
        self.assert_layout_safe(pin, "vung2", "pin_note")

        pyr_base = build_pyramid_3d(CAM_MAIN, show_diag=True, show_sac=False, show_sbd=False, show_agm=False, show_gik=False)
        pyr_sac = build_pyramid_3d(CAM_MAIN, show_diag=True, show_sac=True, show_sbd=False, show_agm=False, show_gik=False)
        pyr_full = build_pyramid_3d(CAM_MAIN, show_diag=True, show_sac=True, show_sbd=True, show_agm=False, show_gik=True)
        self.assert_layout_safe(pyr_full, "vung2", "pyramid_3d")

        s31_r1 = row(T("Đáy hình bình hành tâm"), M_("O"), T("nên"), M_("O"), T("là trung điểm"), M_("AC, BD."))
        s31_r2 = row(M_("G", ORANGE), T("là trọng tâm"), M_(r"\triangle ABC \Rightarrow G \in BO"), T("và"), M_(r"OG = \dfrac{1}{3}OB."))
        s31_r3 = row(T("Trong"), M_("(SAC){:}"), T("gọi"), M_(r"I = AM \cap SO", ORANGE), T("là trọng tâm"), M_(r"\triangle SAC."))
        s31_r4 = row(T("Trong"), M_("(SBD){:}"), T("kéo dài"), M_("GI"), T("cắt"), M_("SD"), T("tại"), M_("K.", PURPLE))
        g31 = layout_left_column([s31_r1, s31_r2, s31_r3, s31_r4], top_y=-1.10, buff=0.30)
        self.assert_layout_safe(g31, "vung3", "buoc1_3d")

        self.speak(
            "s3_1",
            FadeOut(m_all, shift=UP * 0.2), FadeOut(g2_top), FadeOut(th2), FadeOut(g2_bot),
            new_step("Bước 1 · Tìm giao điểm K"),
            FadeIn(pin),
            FadeIn(pyr_base),
            smooth_write(s31_r1),
            max_anim=1.8,
        )
        self.speak(
            "s3_2",
            smooth_write(s31_r2),
            flash_edge(Line(CAM_MAIN.p(*B3), CAM_MAIN.p(*D3)), ORANGE),
            max_anim=1.6,
        )
        self.speak(
            "s3_3",
            FadeTransform(pyr_base, pyr_sac),
            smooth_write(s31_r3),
            max_anim=1.6,
        )
        self.speak(
            "s3_4",
            FadeTransform(pyr_sac, pyr_full),
            smooth_write(s31_r4),
            pause=0.72,
            max_anim=1.8,
        )
        self.mark_qa("hoi3_buoc1_3d")

        # ================= HỒI 3 - BƯỚC 2: TÁCH MẶT CẮT 2D (SBD) =================
        sec_base, sec_sod, sec_gik, sec_braces, sec_so_rat, sec_q, sec_ans = self.build_section_sbd()
        sec_all_check = VGroup(sec_base, sec_braces, sec_so_rat, sec_q)
        self.assert_layout_safe(sec_all_check, "vung2", "mat_cat_2d")

        s32_r1 = row(T("Xét"), M_(r"\triangle SOD"), T("trong mặt phẳng"), M_("(SBD)"), T("và cát tuyến"), M_("GIK.", ORANGE))
        s32_r2 = row(T("Đặt"), M_("OB = OD = a."), T("Ta có"), M_(r"GO = \dfrac{1}{3}a."))
        s32_r3 = row(T("Suy ra"), M_(r"GD = GO + OD = \dfrac{4}{3}a \Rightarrow \dfrac{GD}{GO} = 4.", ORANGE))
        s32_r4 = row(T("Vì"), M_("I"), T("là trọng tâm"), M_(r"\triangle SAC \Rightarrow IS = 2IO \Rightarrow \dfrac{IO}{IS} = \dfrac{1}{2}.", TEAL))
        g32 = layout_left_column([s32_r1, s32_r2, s32_r3, s32_r4], top_y=-1.08, buff=0.28)
        self.assert_layout_safe(g32, "vung3", "buoc2_2d")

        self.speak(
            "s3_5",
            FadeOut(g31, shift=UP * 0.08),
            FadeOut(pyr_full, shift=LEFT * 0.3),
            new_step("Bước 2 · Mặt phẳng (SBD)"),
            FadeIn(sec_base, shift=RIGHT * 0.25),
            FadeIn(sec_q),
            smooth_write(s32_r1),
            max_anim=1.9,
        )
        self.speak(
            "s3_6",
            FadeIn(sec_braces),
            smooth_write(s32_r2),
            smooth_write(s32_r3),
            max_anim=1.9,
        )
        self.speak(
            "s3_7",
            FadeIn(sec_so_rat),
            smooth_write(s32_r4),
            pause=0.72,
            max_anim=1.7,
        )
        self.mark_qa("hoi3_buoc2_mat_cat_2d")

        # ================= HỒI 4 - BƯỚC 3: ÁP DỤNG MENELAUS =================
        s4_r1 = row(T("Áp dụng Menelaus cho"), M_(r"\triangle SOD"), T("với cát tuyến"), M_("GIK:", ORANGE))
        s4_eqs = align_equation_chain(
            [
                r"\dfrac{KS}{KD} \cdot \dfrac{GD}{GO} \cdot \dfrac{IO}{IS} = 1",
                r"\dfrac{KS}{KD} \cdot 4 \cdot \dfrac{1}{2} = 1",
                r"2 \cdot \dfrac{KS}{KD} = 1",
                r"\dfrac{KS}{KD} = \dfrac{1}{2} = 0{,}5.",
            ],
            anchor_sign="=",
            top_y=-1.75,
            buff=0.26,
            math_size=33,
            color=INK,
        )
        s4_r1_grp = layout_left_column([s4_r1], top_y=-1.10, buff=0.20)
        g4 = VGroup(s4_r1_grp, s4_eqs)
        self.assert_layout_safe(g4, "vung3", "buoc3_menelaus")

        # Đường vòng khép kín S -> K -> D -> G -> O -> I -> S trên hình 2D
        men_loop = VMobject(color=PURPLE, stroke_width=4.8)
        men_loop.set_points_as_corners([S2D_S, S2D_K, S2D_D, S2D_G, S2D_O, S2D_I, S2D_S])

        self.speak(
            "s4_1",
            FadeOut(g32, shift=UP * 0.08),
            new_step("Bước 3 · Định lí Menelaus"),
            smooth_write(s4_r1),
            flash_edge(sec_gik, ORANGE),
            max_anim=1.6,
        )
        self.speak(
            "s4_2",
            ShowPassingFlash(men_loop, time_width=0.35, run_time=1.8),
            smooth_write(s4_eqs[0]),
            max_anim=2.0,
        )
        self.speak(
            "s4_3",
            smooth_write(s4_eqs[1]),
            max_anim=1.5,
        )
        self.speak(
            "s4_4",
            LaggedStart(smooth_write(s4_eqs[2]), smooth_write(s4_eqs[3]), lag_ratio=0.45),
            Succession(
                FadeTransform(sec_q, sec_ans, run_time=0.8),
                pulse(sec_ans),
            ),
            pause=0.72,
            max_anim=2.0,
        )
        self.mark_qa("hoi4_buoc3_menelaus")

        # ================= HỒI 5: TỔNG KẾT KHUNG TƯ DUY =================
        # Hình tóm tắt 3D -> 2D cạnh nhau trong Vùng 2
        cam_mini = OrthoCamera3D(origin=(-1.95, 1.50, 0.0), scale=0.58, azim=-60 * DEGREES, elev=21 * DEGREES)
        mini_3d = build_pyramid_3d(
            cam_mini, show_diag=True, show_sac=True, show_sbd=True, show_gik=True,
            show_labels=False, edge_scale=0.85,
        )
        lab_3d = row(T("Không gian 3D", TEXT_SUB), size=23).next_to(mini_3d, DOWN, buff=0.22)
        left_recap = VGroup(mini_3d, lab_3d)

        arrow_mid = Arrow([-0.32, 2.55, 0], [0.42, 2.55, 0], buff=0, color=TEAL, stroke_width=3.6, tip_length=0.2)

        mini_2d = VGroup(sec_base.copy()).scale(0.46).move_to([2.02, 2.55, 0])
        lab_2d = row(T("Phẳng hóa 2D", BLUE), size=23).next_to(mini_2d, DOWN, buff=0.22)
        # Căn thẳng đáy hai nhãn phụ
        lab_2d.shift([0, lab_3d.get_center()[1] - lab_2d.get_center()[1], 0])
        right_recap = VGroup(mini_2d, lab_2d)

        recap_stage = VGroup(left_recap, arrow_mid, right_recap)
        self.assert_layout_safe(recap_stage, "vung2", "recap_stage")

        k1 = row(M_("1.", BLUE), T("Chọn mặt phẳng phụ chứa đoạn cần tính để tìm giao điểm."))
        k2 = row(M_("2.", ORANGE), T("Tách tam giác phẳng chứa cát tuyến và hai tỉ số đã biết."))
        k3 = row(M_("3.", PURPLE), T("Viết tích Menelaus theo vòng"), T("Đỉnh – Điểm – Đỉnh.", PURPLE))
        g5 = layout_left_column([k1, k2, k3], top_y=-1.25, buff=0.38)
        self.assert_layout_safe(g5, "vung3", "tong_ket")

        sec_current = VGroup(sec_base, sec_braces, sec_so_rat, sec_ans)
        self.speak(
            "s5_1",
            FadeOut(g4, shift=UP * 0.08),
            FadeOut(sec_current, shift=UP * 0.15),
            FadeOut(pin),
            new_step("Tổng kết · Ba bước giải"),
            FadeIn(recap_stage, shift=UP * 0.1),
            max_anim=1.6,
        )
        self.speak("s5_2", smooth_write(k1), smooth_write(k2), max_anim=1.9)
        self.speak("s5_3", smooth_write(k3), pause=0.72, max_anim=1.5)
        self.mark_qa("hoi5_tong_ket")

        # ================= HỒI 6: CHỐT ĐÁP ÁN & CTA =================
        ans_content = VGroup(
            row(T("Đáp số:", ANS_BORDER), M_(r"\dfrac{KS}{KD} = \dfrac{1}{2} = 0{,}5.")),
        )
        ans_box = make_box(ans_content, border_color=ANS_BORDER, fill_color=ANS_BG, pad_x=0.45, pad_y=0.28)
        ans_box.move_to([0, -2.85, 0])
        cta = row(T("Theo dõi Ga Toán Học để học thêm Toán", TEXT_SUB), M_("11.", TEXT_SUB), size=25).move_to([0, -6.75, 0])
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
