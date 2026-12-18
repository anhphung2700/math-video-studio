from manim import *
from studio_core import *
import numpy as np

SEGMENTS = [
    # Hồi 1 - Hook & toàn văn đề
    ("s1_1", "Tứ diện có các cặp cạnh đối bằng nhau, luôn giấu sẵn một hình hộp bên trong."),
    ("s1_2", "Đề bài cho khung kim loại dạng tứ diện A B C D, với A B bằng C D bằng bốn mươi xen-ti-mét, "
             "A C bằng B D bằng năm mươi, A D bằng B C bằng sáu mươi xen-ti-mét."),
    ("s1_3", "Người ta chọn một điểm M bên trong khối tứ diện, rồi hàn bốn thanh kim loại "
             "M A, M B, M C, M D để gia cố khung."),
    ("s1_4", "Hỏi tổng độ dài nhỏ nhất của bốn thanh là bao nhiêu xen-ti-mét, làm tròn đến hàng đơn vị."),
    # Hồi 2 - Tóm tắt & dựng hình
    ("s2_1", "Tóm tắt lại, tứ diện có ba cặp cạnh đối lần lượt bằng bốn mươi, năm mươi và sáu mươi."),
    ("s2_2", "Điểm M nằm trong khối, nối tới bốn đỉnh bằng bốn thanh kim loại."),
    ("s2_3", "Ta cần tìm giá trị nhỏ nhất của tổng M A cộng M B cộng M C cộng M D."),
    # Bước 1 - lồng vào hộp
    ("s3_1", "Bước một. Ba cặp cạnh đối bằng nhau gợi ý lồng tứ diện vào một hình hộp chữ nhật."),
    ("s3_2", "Mỗi cạnh của tứ diện là một đường chéo mặt hộp. Gọi ba kích thước hộp là a, b, c."),
    ("s3_3", "Theo Py-ta-go, a bình cộng b bình bằng bốn mươi bình, a bình cộng c bình bằng năm mươi bình, "
             "b bình cộng c bình bằng sáu mươi bình."),
    ("s3_4", "Cộng vế ba đẳng thức rồi chia hai, ta được a bình cộng b bình cộng c bình bằng ba nghìn tám trăm năm mươi."),
    # Bước 2 - tâm hộp & mặt cắt
    ("s3_5", "Bước hai. Cắt hộp theo mặt chéo chứa hai cạnh đứng qua A và B."),
    ("s3_6", "Mặt cắt là hình chữ nhật, cạnh trên bằng bốn mươi, cạnh đứng bằng c."),
    ("s3_7", "Đường chéo hộp d có d bình bằng a bình cộng b bình cộng c bình, nên d bằng căn ba nghìn tám trăm năm mươi."),
    ("s3_8", "Tâm hộp O là trung điểm mọi đường chéo, nên O cách đều bốn đỉnh, khoảng cách R bằng d chia hai."),
    # Bước 3 - bất đẳng thức vectơ
    ("s3_9", "Bước ba. O là trung điểm đoạn nối trung điểm A B và C D, nên O là trọng tâm tứ diện."),
    ("s3_10", "Do đó tổng bốn véc-tơ O A, O B, O C, O D bằng véc-tơ không."),
    ("s3_11", "Với mọi điểm M, độ dài M A nhân R luôn lớn hơn hoặc bằng tích vô hướng véc-tơ M A với véc-tơ O A."),
    ("s3_12", "Cộng bốn bất đẳng thức, phần chứa véc-tơ M O triệt tiêu, chỉ còn bốn R bình."),
    ("s3_13", "Vậy tổng bốn thanh lớn hơn hoặc bằng bốn R, dấu bằng xảy ra khi M trùng tâm O."),
    # Bước 4 - thay số
    ("s3_14", "Bước bốn. Giá trị nhỏ nhất bằng bốn R, tức là hai lần đường chéo hộp."),
    ("s3_15", "Ta được hai căn ba nghìn tám trăm năm mươi, xấp xỉ một trăm hai mươi tư phẩy một xen-ti-mét."),
    # Hồi 5 - khung tư duy
    ("s4_1", "Tóm lại, tứ diện có ba cặp cạnh đối bằng nhau luôn lồng được vào một hình hộp chữ nhật."),
    ("s4_2", "Điểm làm tổng khoảng cách tới bốn đỉnh nhỏ nhất chính là tâm hộp, "
             "và tổng đó bằng hai lần đường chéo hộp."),
    ("s4_3", "Công thức nhanh: lấy căn của hai lần tổng bình phương ba cạnh."),
    # Hồi 6 - đáp án & CTA
    ("s5_1", "Vậy tổng độ dài nhỏ nhất của bốn thanh kim loại xấp xỉ một trăm hai mươi tư xen-ti-mét."),
    ("s5_2", "Nếu thấy hay, hãy theo dõi kênh Ga Toán Học để học thêm nhiều mẹo hình không gian nhé."),
]

INK = TEXT_MAIN
ROD = AMBER
SEC = TEAL
COL40, COL50, COL60 = BLUE, ORANGE, PURPLE

# ---------------------------------------------------------------- hình học thật R^3 (đơn vị cm)
L40, L50, L60 = 40.0, 50.0, 60.0
SUM_ABC = (L40 ** 2 + L50 ** 2 + L60 ** 2) / 2          # a^2 + b^2 + c^2 = 3850
A_ = np.sqrt(SUM_ABC - L60 ** 2)                        # a^2 = 250
B_ = np.sqrt(SUM_ABC - L50 ** 2)                        # b^2 = 1350
C_ = np.sqrt(SUM_ABC - L40 ** 2)                        # c^2 = 2250
V = {
    "A": np.array([0.0, 0.0, C_]), "B": np.array([A_, B_, C_]),
    "C": np.array([A_, 0.0, 0.0]), "D": np.array([0.0, B_, 0.0]),
    "E": np.array([A_, 0.0, C_]), "F": np.array([0.0, B_, C_]),
    "A'": np.array([0.0, 0.0, 0.0]), "B'": np.array([A_, B_, 0.0]),
}
O3 = np.array([A_, B_, C_]) / 2
TET = ["A", "B", "C", "D"]
TET_EDGES = [("A", "B", COL40), ("C", "D", COL40), ("A", "C", COL50), ("B", "D", COL50),
             ("A", "D", COL60), ("B", "C", COL60)]
BOX_FACES = [["A'", "C", "E", "A"], ["D", "B'", "B", "F"], ["A'", "D", "F", "A"],
             ["C", "B'", "B", "E"], ["A'", "C", "B'", "D"], ["A", "E", "B", "F"]]
TET_FACES = [["A", "B", "C"], ["A", "B", "D"], ["A", "C", "D"], ["B", "C", "D"]]
M0 = 0.34 * V["A"] + 0.24 * V["B"] + 0.22 * V["C"] + 0.20 * V["D"]
D_DIAG = np.sqrt(SUM_ABC)
R_ = D_DIAG / 2


def dist(p, q):
    return float(np.linalg.norm(np.asarray(p) - np.asarray(q)))


# ---- kiểm tra hình học trước khi render
assert abs(dist(V["A"], V["B"]) - L40) < 1e-9 and abs(dist(V["C"], V["D"]) - L40) < 1e-9
assert abs(dist(V["A"], V["C"]) - L50) < 1e-9 and abs(dist(V["B"], V["D"]) - L50) < 1e-9
assert abs(dist(V["A"], V["D"]) - L60) < 1e-9 and abs(dist(V["B"], V["C"]) - L60) < 1e-9
assert all(abs(dist(O3, V[k]) - R_) < 1e-9 for k in TET)
assert np.allclose(sum(V[k] for k in TET) / 4, O3)                     # O là trọng tâm
assert abs(dist(V["A"], V["B'"]) ** 2 - SUM_ABC) < 1e-9                # đường chéo mặt cắt
assert np.allclose((V["A"] + V["B'"]) / 2, O3)                         # O trên AB'
for u, v in ((V["E"] - V["A"], V["F"] - V["A"]), (V["E"] - V["A"], V["A'"] - V["A"]),
             (V["B"] - V["A"], V["A'"] - V["A"])):
    assert abs(np.dot(u, v)) < 1e-9                                    # các góc vuông của hộp / mặt cắt
assert abs(np.sqrt(2 * (L40 ** 2 + L50 ** 2 + L60 ** 2)) - 4 * R_) < 1e-9
assert round(4 * R_) == 124

# ---------------------------------------------------------------- camera
SCALE = 0.083
STAGE_C = np.array([0.0, 2.52, 0.0])
AZ0, EL0 = -58 * DEGREES, 22 * DEGREES
D_AZ = 18 * DEGREES


def make_cam(az, scale=SCALE, center=STAGE_C):
    c = OrthoCamera3D(scale=scale, azim=az, elev=EL0)
    return OrthoCamera3D(origin=center - c.p(*O3), scale=scale, azim=az, elev=EL0)


def check_cam(cam):
    pts = {k: cam.p(*v) for k, v in V.items()}
    keys = list(pts)
    for i in range(len(keys)):
        for j in range(i + 1, len(keys)):
            d = np.linalg.norm(pts[keys[i]] - pts[keys[j]])
            assert d > 0.15, f"Trùng ảnh {keys[i]} {keys[j]}: {d:.3f}"
    po = cam.p(*O3)
    for k in keys:   # tâm O không nằm trùng ảnh đỉnh nào
        assert np.linalg.norm(pts[k] - po) > 0.15


def outward_visible(cam, names, solid_center):
    pts = [V[n] for n in names]
    n = np.cross(pts[1] - pts[0], pts[2] - pts[0])
    if np.dot(n, np.mean(pts, axis=0) - solid_center) < 0:
        n = -n
    return float(np.dot(n, cam.view_dir)) > 1e-9


def hidden_edges(cam, faces, center):
    vis = {}
    for f in faces:
        ok = outward_visible(cam, f, center)
        for i in range(len(f)):
            e = frozenset((f[i], f[(i + 1) % len(f)]))
            vis[e] = vis.get(e, False) or ok
    return {e for e, ok in vis.items() if not ok}


def seg(cam, a, b, color, hidden, width=None):
    pa, pb = cam.p(*V[a]) if isinstance(a, str) else cam.p(*a), cam.p(*V[b]) if isinstance(b, str) else cam.p(*b)
    if hidden:
        return DashedLine(pa, pb, color=color, stroke_width=2.0, stroke_opacity=0.62,
                          dash_length=0.11, dashed_ratio=0.55)
    return Line(pa, pb, color=color, stroke_width=width or 3.4)


def box_mob(cam):
    hid = hidden_edges(cam, BOX_FACES, O3)
    edges = set()
    for f in BOX_FACES:
        for i in range(4):
            edges.add(frozenset((f[i], f[(i + 1) % 4])))
    back, front = VGroup(), VGroup()
    for e in sorted(edges, key=lambda s: sorted(s)):
        a, b = sorted(e)
        if e in hid:
            back.add(DashedLine(cam.p(*V[a]), cam.p(*V[b]), color=TEXT_SUB, stroke_width=1.6,
                                stroke_opacity=0.55, dash_length=0.09, dashed_ratio=0.5))
        else:
            front.add(Line(cam.p(*V[a]), cam.p(*V[b]), color=TEXT_SUB, stroke_width=2.0))
    return VGroup(back, front)


def tet_mob(cam):
    faces = cam.sorted_faces([[V[n] for n in f] for f in TET_FACES], color=BLUE_FILL, opacity=0.13)
    hid = hidden_edges(cam, TET_FACES, O3)
    edges = VGroup()
    for a, b, col in TET_EDGES:
        edges.add(seg(cam, a, b, col, frozenset((a, b)) in hid))
    g = VGroup(faces, edges)
    g.edges = edges
    return g


def out_dir(cam, pt3, center3=O3):
    d = cam.p(*pt3) - cam.p(*center3)
    return d / np.linalg.norm(d)


def vlab_mob(cam, names=("A", "B", "C", "D"), size=36):
    g = VGroup()
    for n in names:
        p = cam.p(*V[n])
        lab = MathTex(n, font_size=size, color=INK).set_stroke(BG, width=6, background=True)
        lab.move_to(p + out_dir(cam, V[n]) * 0.30)
        g.add(VGroup(Dot(p, radius=0.06, color=INK), lab))
    return g


def num_mob(cam):
    g = VGroup()
    for (a, b, col), txt in ((("A", "B", COL40), "40"), (("A", "C", COL50), "50"), (("B", "C", COL60), "60")):
        mid3 = (V[a] + V[b]) / 2
        p = cam.p(*mid3)
        e = cam.p(*V[b]) - cam.p(*V[a])
        nrm = np.array([-e[1], e[0], 0.0])
        nrm /= np.linalg.norm(nrm)
        if np.dot(nrm, p - cam.p(*O3)) < 0:
            nrm = -nrm
        m = MathTex(txt, font_size=30, color=col).set_stroke(BG, width=6, background=True)
        m.move_to(p + nrm * 0.21)
        g.add(m)
    return g


def abc_mob(cam):
    g = VGroup()
    for (a, b), txt in ((("A'", "C"), "a"), (("C", "B'"), "b"), (("A'", "A"), "c")):
        p = cam.p(*((V[a] + V[b]) / 2))
        d = p - cam.p(*O3)
        d /= np.linalg.norm(d)
        m = MathTex(txt, font_size=32, color=TEXT_SUB).set_stroke(BG, width=6, background=True)
        m.move_to(p + d * 0.26)
        g.add(m)
    return g


def o_mob(cam):
    p = cam.p(*O3)
    lab = MathTex("O", font_size=32, color=SEC).set_stroke(BG, width=6, background=True)
    lab.next_to(p, LEFT, buff=0.12)
    return VGroup(Dot(p, radius=0.06, color=SEC), lab)


def section_mob(cam):
    poly = Polygon(*[cam.p(*V[n]) for n in ("A", "B", "B'", "A'")], color=SEC, stroke_width=2.2,
                   fill_color=SEC, fill_opacity=0.16)
    diag = DashedLine(cam.p(*V["A"]), cam.p(*V["B'"]), color=SEC, stroke_width=2.4,
                      dash_length=0.12, dashed_ratio=0.6)
    labs = vlab_mob(cam, ("A'", "B'"), size=32)
    return VGroup(poly, diag, labs)


def rods_mob(cam, m3, show_label=True):
    g = VGroup()
    pm = cam.p(*m3)
    for n in TET:
        g.add(DashedLine(pm, cam.p(*V[n]), color=ROD, stroke_width=2.6, dash_length=0.10, dashed_ratio=0.6))
    g.add(Dot(pm, radius=0.07, color=ROD))
    if show_label:
        lab = MathTex("M", font_size=32, color=ROD).set_stroke(BG, width=6, background=True)
        lab.next_to(pm, RIGHT, buff=0.12).shift(DOWN * 0.08)
        g.add(lab)
    return g


def T(s, c=INK):
    return ("t", s, c)


def M_(s, c=INK):
    return ("m", s, c)


def row(*parts, size=30):
    return make_inline_row(list(parts), text_size=size)


class TuDienGanDeuTongMinScene(StudioMathScene):
    def construct(self):
        cam0 = make_cam(AZ0)
        cam1 = make_cam(AZ0 + D_AZ)
        cam_s = make_cam(AZ0 + D_AZ, scale=SCALE * 0.78, center=np.array([-1.85, 2.52, 0]))
        for c in (cam0, cam1, cam_s, make_cam(AZ0 + D_AZ / 2)):
            check_cam(c)

        title = make_title("Tứ diện gần đều")
        # ================= HỒI 1: Hook + toàn văn đề =================
        step = make_step_label("Đề bài")
        p1 = make_paragraph([("b", "Câu 5."), ("t", "Một khung kim loại có dạng tứ diện"), ("m", "ABCD"),
                             ("t", "với"), ("m", r"AB = CD = 40\text{ cm},"), ("m", r"AC = BD = 50\text{ cm}"),
                             ("t", "và"), ("m", r"AD = BC = 60\text{ cm}.")], text_size=29)
        p2 = make_paragraph([("t", "Người ta chọn một điểm"), ("m", "M"),
                             ("t", "nằm bên trong khối tứ diện rồi hàn bốn thanh kim loại thẳng"),
                             ("m", "MA, MB, MC, MD"), ("t", "để gia cố khung.")], text_size=29)
        p3 = make_paragraph([("t", "Tổng độ dài nhỏ nhất của bốn thanh kim loại đó là bao nhiêu xentimét"),
                             ("t", "(kết quả làm tròn đến hàng đơn vị)?")], text_size=29)
        top = 4.9
        for p in (p1, p2, p3):
            p.shift(UP * (top - p.get_top()[1]))
            top = p.get_bottom()[1] - 0.42
        de = VGroup(p1, p2, p3)
        self.assert_layout_safe(de, "vung2_3", "de_bai")
        for p in (p1, p2, p3):
            p.set_opacity(0.28)

        self.speak("s1_1", smooth_write(title), smooth_reveal(step), FadeIn(de, shift=UP * 0.08), pause=0.32)
        self.speak("s1_2", p1.animate.set_opacity(1.0), pause=0.32)
        self.speak("s1_3", p1.animate.set_opacity(0.28), p2.animate.set_opacity(1.0), pause=0.32)
        self.speak("s1_4", p2.animate.set_opacity(0.28), p3.animate.set_opacity(1.0), pause=0.72)
        self.mark_qa("hoi1_de_bai")

        # ================= HỒI 2: Tóm tắt & dựng hình =================
        step2 = make_step_label("Tóm tắt")
        tet = tet_mob(cam0)
        vlab = vlab_mob(cam0)
        nums = num_mob(cam0)
        rods = rods_mob(cam0, M0)
        r21 = row(T("Ba cặp cạnh đối bằng nhau")).set_color(INK)
        r22 = row(M_(r"AB = CD,\quad AC = BD,\quad AD = BC."))
        g2 = layout_left_column([r21, r22], top_y=-1.18)
        q_box = make_box(VGroup(row(T("Tìm giá trị nhỏ nhất của")),
                                row(M_(r"MA + MB + MC + MD", ROD))).arrange(DOWN, buff=0.2),
                         border_color=TEAL)
        q_box.move_to([0, -3.85, 0])
        self.assert_layout_safe(VGroup(g2, q_box), "vung3", "hoi2")
        self.assert_layout_safe(VGroup(tet, vlab, nums, rods), "vung2", "hinh_hoi2")

        self.speak("s2_1", FadeOut(de, shift=UP * 0.3), FadeOut(step), smooth_reveal(step2),
                   LaggedStart(FadeIn(tet.submobjects[0]), Create(tet.edges), FadeIn(vlab), FadeIn(nums),
                               lag_ratio=0.3),
                   smooth_reveal(g2), pause=0.32)
        self.speak("s2_2", LaggedStart(*[Create(m) for m in rods[:4]], lag_ratio=0.2), FadeIn(rods[4:]),
                   pause=0.32)
        self.speak("s2_3", smooth_reveal(q_box), pause=0.72)
        self.mark_qa("hoi2_tom_tat")
        self.add(tet, vlab, nums, rods)   # gom các mảnh đã thêm rời về đúng nhóm cha

        # ================= BƯỚC 1: lồng vào hộp =================
        step3 = make_step_label("Bước 1 · Lồng vào hình hộp")
        rot = ValueTracker(0.0)
        box_op = ValueTracker(0.0)

        def live():
            c = make_cam(AZ0 + rot.get_value())
            b = box_mob(c).set_opacity(box_op.get_value())
            return VGroup(b, tet_mob(c), vlab_mob(c), num_mob(c))

        live_fig = always_redraw(live)
        self.remove(tet, vlab, nums)
        self.add(live_fig)
        self.speak("s3_1", FadeOut(VGroup(g2, q_box), shift=UP * 0.08), FadeOut(rods), FadeOut(step2),
                   smooth_reveal(step3), box_op.animate.set_value(1.0), rot.animate.set_value(D_AZ),
                   max_anim=2.6, pause=0.32)
        self.remove(live_fig)
        box = box_mob(cam1)
        tet, vlab, nums = tet_mob(cam1), vlab_mob(cam1), num_mob(cam1)
        abc = abc_mob(cam1)
        self.add(box, tet, vlab, nums)

        b1 = row(T("Gọi ba kích thước hộp là"), M_("a,\, b,\, c."))
        b2 = row(M_(r"a^2 + b^2 = 40^2", COL40))
        b3 = row(M_(r"a^2 + c^2 = 50^2", COL50))
        b4 = row(M_(r"b^2 + c^2 = 60^2", COL60))
        b5 = row(T("Cộng vế"), M_(r"a^2 + b^2 + c^2 = \dfrac{40^2 + 50^2 + 60^2}{2} = 3850."))
        g31 = layout_left_column([b1, b2, b3, b4, b5], top_y=-1.12, buff=0.24)
        for r_ in (b2, b3, b4):
            r_.shift(RIGHT * 0.35)
        self.assert_layout_safe(g31, "vung3", "buoc1")
        self.assert_layout_safe(VGroup(box, tet, vlab, nums, abc), "vung2", "hinh_buoc1")
        self.speak("s3_2", flash_edge(tet.edges[0]), flash_edge(tet.edges[2]), flash_edge(tet.edges[4]),
                   FadeIn(abc), smooth_reveal(b1), pause=0.32)
        self.speak("s3_3", LaggedStart(smooth_write(b2), smooth_write(b3), smooth_write(b4), lag_ratio=0.45),
                   max_anim=2.4, pause=0.32)
        self.speak("s3_4", smooth_write(b5), pause=0.72)
        self.mark_qa("buoc1_hop_chu_nhat")

        # ================= BƯỚC 2: mặt cắt & tâm hộp =================
        step4 = make_step_label("Bước 2 · Mặt cắt chéo và tâm hộp")
        sec3 = section_mob(cam_s)
        o3 = o_mob(cam_s)
        # mặt cắt 2D phóng to (khớp tỉ lệ thật 40 : c)
        K = 0.056
        cx, cy = 1.95, 2.52
        w2, h2 = L40 * K, C_ * K
        P2 = {"A": np.array([cx - w2 / 2, cy + h2 / 2, 0]), "B": np.array([cx + w2 / 2, cy + h2 / 2, 0]),
              "B'": np.array([cx + w2 / 2, cy - h2 / 2, 0]), "A'": np.array([cx - w2 / 2, cy - h2 / 2, 0])}
        rect = Polygon(P2["A"], P2["B"], P2["B'"], P2["A'"], color=SEC, stroke_width=3.0,
                       fill_color=SEC, fill_opacity=0.10)
        top_edge = Line(P2["A"], P2["B"], color=COL40, stroke_width=3.6)
        diag1 = Line(P2["A"], P2["B'"], color=SEC, stroke_width=3.0)
        diag2 = DashedLine(P2["A'"], P2["B"], color=SEC, stroke_width=2.0, stroke_opacity=0.6, dash_length=0.1)
        ra = studio_right_angle(Line(P2["A'"], P2["A"]), Line(P2["A'"], P2["B'"]), length=0.22)
        labs2 = VGroup()
        for n, d in (("A", UL), ("B", UR), ("B'", DR), ("A'", DL)):
            labs2.add(MathTex(n, font_size=34, color=INK).next_to(P2[n], d, buff=0.08))
        o2 = VGroup(Dot((P2["A"] + P2["B'"]) / 2, radius=0.065, color=SEC),
                    MathTex("O", font_size=32, color=SEC).next_to((P2["A"] + P2["B'"]) / 2, LEFT, buff=0.14))
        n40 = MathTex("40", font_size=30, color=COL40).next_to(top_edge, UP, buff=0.1)
        nc = MathTex("c", font_size=32, color=TEXT_SUB).next_to(Line(P2["A'"], P2["A"]), LEFT, buff=0.12)
        nd_pos = (P2["A"] * 0.72 + P2["B'"] * 0.28)
        dvec = P2["B'"] - P2["A"]
        nd = MathTex("d", font_size=32, color=SEC).move_to(nd_pos + np.array([dvec[1], -dvec[0], 0]) /
                                                           np.linalg.norm(dvec) * -0.24)
        sec2 = VGroup(rect, top_edge, diag2, diag1, ra, labs2, o2, n40, nc, nd)
        # mặt cắt 2D phải khớp số đo thật
        assert abs(np.linalg.norm(P2["B'"] - P2["A"]) / K - D_DIAG) < 1e-9

        c1 = row(T("Mặt cắt"), M_("AA'B'B"), T("là hình chữ nhật nên"))
        c2 = row(M_(r"d^2 = AB'^2 = 40^2 + c^2 = a^2 + b^2 + c^2", SEC))
        c3 = row(M_(r"\Rightarrow d = \sqrt{3850} \approx 62{,}05\text{ cm}."))
        c4 = row(T("Tâm"), M_("O", SEC), T("là trung điểm mọi đường chéo nên"))
        c5 = row(M_(r"OA = OB = OC = OD = R = \dfrac{d}{2}.", SEC))
        g32 = layout_left_column([c1, c2, c3, c4, c5], top_y=-1.12, buff=0.26)
        for r_ in (c2, c3, c5):
            r_.shift(RIGHT * 0.35)
        self.assert_layout_safe(g32, "vung3", "buoc2")

        self.assert_layout_safe(VGroup(box_mob(cam_s), tet_mob(cam_s), vlab_mob(cam_s), sec3, o3, sec2),
                                "vung2", "hinh_buoc2")
        self.speak("s3_5", FadeOut(g31, shift=UP * 0.08), FadeOut(step3), smooth_reveal(step4),
                   FadeOut(nums), FadeOut(abc),
                   LaggedStart(AnimationGroup(Transform(box, box_mob(cam_s)), Transform(tet, tet_mob(cam_s)),
                                              Transform(vlab, vlab_mob(cam_s))),
                               FadeIn(sec3), lag_ratio=0.7),
                   max_anim=2.2, pause=0.32)
        self.speak("s3_6", TransformFromCopy(sec3[0], rect), FadeIn(VGroup(top_edge, ra, labs2, n40, nc)),
                   smooth_reveal(c1), pause=0.32)
        self.speak("s3_7", Create(diag1), FadeIn(nd), smooth_write(c2), smooth_write(c3), max_anim=2.2, pause=0.32)
        self.speak("s3_8", Create(diag2), FadeIn(o2), FadeIn(o3), smooth_reveal(c4), smooth_write(c5),
                   max_anim=2.2, pause=0.72)
        self.mark_qa("buoc2_mat_cat")

        # ================= BƯỚC 3: bất đẳng thức vectơ =================
        step5 = make_step_label("Bước 3 · Bất đẳng thức vectơ")
        o_big = o_mob(cam1)
        mt = ValueTracker(0.0)
        live_rods = always_redraw(lambda: rods_mob(cam1, M0 + (O3 - M0) * mt.get_value(),
                                                   show_label=mt.get_value() < 0.98))
        d1 = row(T("Vì"), M_("O"), T("là trọng tâm tứ diện nên"))
        d2 = row(M_(r"\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} + \overrightarrow{OD}"
                    r" = \vec{0}.", SEC))
        d3 = row(M_(r"MA \cdot R \ge \overrightarrow{MA} \cdot \overrightarrow{OA}"
                    r" = \overrightarrow{MO} \cdot \overrightarrow{OA} + R^2"))
        d4 = row(M_(r"\Rightarrow R\,(MA + MB + MC + MD) \ge 0 + 4R^2"))
        d5 = row(T("Vậy"), M_(r"MA + MB + MC + MD \ge 4R.", ROD))
        g33 = layout_left_column([d1, d2, d3, d4, d5], top_y=-1.10, buff=0.26)
        d2.shift(RIGHT * 0.35)
        self.assert_layout_safe(g33, "vung3", "buoc3")
        mid_ab, mid_cd = (V["A"] + V["B"]) / 2, (V["C"] + V["D"]) / 2
        mids = VGroup(DashedLine(cam1.p(*mid_ab), cam1.p(*mid_cd), color=SEC, stroke_width=2.2,
                                 stroke_opacity=0.8, dash_length=0.1),
                      Dot(cam1.p(*mid_ab), radius=0.05, color=SEC), Dot(cam1.p(*mid_cd), radius=0.05, color=SEC))
        self.speak("s3_9", FadeOut(VGroup(sec2, sec3), shift=UP * 0.08), FadeOut(g32, shift=UP * 0.08),
                   FadeOut(step4), smooth_reveal(step5),
                   LaggedStart(AnimationGroup(Transform(box, box_mob(cam1)), Transform(tet, tet_mob(cam1)),
                                              Transform(vlab, vlab_mob(cam1)), Transform(o3, o_big)),
                               AnimationGroup(Create(mids), smooth_reveal(d1)), lag_ratio=0.6),
                   max_anim=2.4, pause=0.32)
        self.speak("s3_10", smooth_write(d2), pause=0.32)
        self.add(live_rods)
        self.speak("s3_11", FadeIn(live_rods), smooth_write(d3), pause=0.32)
        self.speak("s3_12", smooth_reveal(d4), pause=0.32)
        self.speak("s3_13", mt.animate.set_value(1.0), smooth_reveal(d5), max_anim=2.2, pause=0.72)
        self.mark_qa("buoc3_bat_dang_thuc")

        # ================= BƯỚC 4: thay số =================
        step6 = make_step_label("Bước 4 · Thay số")
        e1 = row(T("Dấu bằng khi"), M_(r"M \equiv O"), T("nên giá trị nhỏ nhất là"))
        e2 = row(M_(r"4R = 2d = 2\sqrt{3850}", ROD))
        e3 = row(M_(r"= \sqrt{2\left(40^2 + 50^2 + 60^2\right)} \approx 124{,}1\text{ cm}."))
        g34 = layout_left_column([e1, e2, e3], top_y=-1.18, buff=0.30)
        e2.shift(RIGHT * 0.35)
        e3.shift(RIGHT * 0.35)
        self.assert_layout_safe(g34, "vung3", "buoc4")
        self.speak("s3_14", FadeOut(g33, shift=UP * 0.08), FadeOut(mids), FadeOut(step5), smooth_reveal(step6),
                   smooth_reveal(e1), smooth_write(e2), pause=0.32)
        self.speak("s3_15", smooth_write(e3), pause=0.72)
        self.mark_qa("buoc4_thay_so")

        # ================= HỒI 5: khung tư duy =================
        step7 = make_step_label("Khung tư duy")
        k1 = make_paragraph([("t", "Tứ diện có ba cặp cạnh đối bằng nhau thì lồng được vào một hình hộp chữ nhật.")],
                            text_size=28)
        k2 = make_paragraph([("t", "Tâm hộp cho tổng khoảng cách tới bốn đỉnh nhỏ nhất, "
                                   "bằng hai lần đường chéo.")], text_size=28)
        k3 = make_paragraph([("t", "Công thức nhanh"), ("m", r"\min = \sqrt{2\left(m^2 + n^2 + p^2\right)}", ROD),
                             ("t", "với"), ("m", "m, n, p"), ("t", "là độ dài ba cặp cạnh đối.")], text_size=28)
        top = -1.18
        for p in (k1, k2, k3):
            p.shift(UP * (top - p.get_top()[1]))
            top = p.get_bottom()[1] - 0.34
        k = VGroup(k1, k2, k3)
        self.assert_layout_safe(k, "vung3", "khung_tu_duy")
        self.speak("s4_1", FadeOut(g34, shift=UP * 0.08), FadeOut(step6), smooth_reveal(step7),
                   smooth_reveal(k1), pause=0.32)
        self.speak("s4_2", smooth_reveal(k2), pause=0.32)
        self.speak("s4_3", smooth_reveal(k3), pause=0.72)
        self.mark_qa("hoi5_khung_tu_duy")

        # ================= HỒI 6: đáp án & CTA =================
        step8 = make_step_label("Đáp án")
        ans = make_box(VGroup(row(T("Tổng độ dài nhỏ nhất của bốn thanh")),
                              row(M_(r"MA + MB + MC + MD \approx 124\text{ cm}."))).arrange(DOWN, buff=0.22),
                       border_color=ANS_BORDER, fill_color=ANS_BG, fill_opacity=1.0, pad_x=0.4, pad_y=0.3)
        ans.move_to([0, -2.9, 0])
        cta = row(T("Theo dõi Ga Toán Học để học thêm mẹo hay.", TEXT_SUB), size=26)
        cta.move_to([0, -6.75, 0])
        self.assert_layout_safe(ans, "vung3", "dap_an")
        self.assert_layout_safe(cta, "vung4", "cta")
        self.speak("s5_1", FadeOut(k, shift=UP * 0.08), FadeOut(step7), smooth_reveal(step8),
                   smooth_reveal(ans), pause=0.32)
        self.speak("s5_2", smooth_reveal(cta), pause=0.72)
        self.mark_qa("hoi6_dap_an")
