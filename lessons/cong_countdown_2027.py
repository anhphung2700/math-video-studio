"""Cổng chào parabol Countdown 2027: chi phí nhỏ nhất (bản đặc biệt Tết Dương lịch 01/01/2027).

Nền đêm lễ hội chỉ áp dụng riêng bài này: đổi bảng màu TRƯỚC khi nạp studio_core, và ghép lớp nền động
(pháo hoa, bụi vàng, laser, đồng hồ) phía sau nội dung ngay khi xuất từng khung hình (lớp `NightFX`).
"""
import importlib
import os
from concurrent.futures import ThreadPoolExecutor

import numpy as np
from manim import *
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter

import studio_core
import studio_core.base_scene
import studio_core.math_kit
import studio_core.theme as _theme
import studio_core.typography

NIGHT = dict(
    BG="#0A1130", GRID="#1C2A55", TEXT_MAIN="#F8FAFC", TEXT_SUB="#B4C2DE", NOTE_GRAY="#C6D2EA", HAIRLINE="#465788",
    BLUE="#7CC4FF", BLUE_FILL="#3B82F6", ORANGE="#FFC83D", ORANGE_FILL="#F5B301",
    PINK="#FF7A7A", PINK_FILL="#EF4444", TEAL="#FFC83D", AMBER="#FFC83D",
    ANS_BG="#3A2606", ANS_BORDER="#FFC83D",
)
for _k, _v0 in NIGHT.items():
    setattr(_theme, _k, _v0)
for _m in (studio_core.typography, studio_core.math_kit, studio_core.base_scene, studio_core):
    importlib.reload(_m)
from studio_core import *  # noqa: E402,F401,F403

DE_BAI = (
    "Tại quảng trường trung tâm, ban tổ chức đại nhạc hội Countdown đón Tết Dương lịch mồng một tháng một năm "
    "hai nghìn không trăm hai mươi bảy dựng một cổng chào sân khấu có mặt tiền dạng hình phẳng giới hạn bởi mặt đất "
    "và một đường parabol P đối xứng qua trục thẳng đứng. "
    "Chân cổng rộng ba mươi tám mét, đỉnh vòm cao mười chín mét so với mặt đất. "
    "Bên trong cổng, người ta lắp một màn hình LED hình chữ nhật A B C D nội tiếp để đếm ngược tới khoảnh khắc "
    "không giờ không phút ngày mồng một tháng một năm hai nghìn không trăm hai mươi bảy, "
    "cạnh đáy A B nằm trên mặt đất, hai đỉnh C, D nằm trên P. "
    "Phần mặt cổng còn lại được đường thẳng C D chia thành hai khu vực: "
    "Màn hình LED A B C D: đơn giá hai triệu đồng trên một mét vuông. "
    "Hai cánh bên, phần dưới đường thẳng C D, nằm ngoài màn hình LED: lắp mành đèn sao băng vàng với đơn giá "
    "sáu triệu đồng trên một mét vuông. "
    "Phần vòm trên, giữa parabol P và đường thẳng C D: lắp cụm đèn laser Countdown với đơn giá "
    "mười triệu đồng trên một mét vuông. "
    "Đơn giá ba khu vực tạo thành cấp số cộng đẹp mắt: hai, sáu, mười triệu đồng trên một mét vuông. "
    "Hỏi tổng chi phí thi công toàn bộ mặt cổng chào nhỏ nhất bằng bao nhiêu triệu đồng? "
    "Làm tròn kết quả đến hàng đơn vị."
)

# (id, lời thoại, nhịp nghỉ sau câu)
SCRIPT = [
    ("s1_0", "Màn hình càng to, chi phí càng rẻ? Đa số mắc bẫy ngay ở đây.", 0.5),
    ("s1_1", "Đề hơi dài, mình cùng đọc kỹ nhé.", 0.32),
    ("s1_2", "Tại quảng trường trung tâm, ban tổ chức đại nhạc hội Countdown đón Tết Dương lịch mồng một tháng một năm "
             "hai nghìn không trăm hai mươi bảy dựng một cổng chào sân khấu có mặt tiền dạng hình phẳng giới hạn bởi "
             "mặt đất và một đường parabol P đối xứng qua trục thẳng đứng. "
             "Chân cổng rộng ba mươi tám mét, đỉnh vòm cao mười chín mét so với mặt đất.", 0.32),
    ("s1_3", "Bên trong cổng, người ta lắp một màn hình LED hình chữ nhật A B C D nội tiếp để đếm ngược tới khoảnh khắc "
             "không giờ không phút ngày mồng một tháng một năm hai nghìn không trăm hai mươi bảy, "
             "cạnh đáy A B nằm trên mặt đất, hai đỉnh C, D nằm trên P. "
             "Phần mặt cổng còn lại được đường thẳng C D chia thành hai khu vực:", 0.72),
    ("s1_4", "Màn hình LED A B C D: đơn giá hai triệu đồng trên một mét vuông.", 0.32),
    ("s1_5", "Hai cánh bên, phần dưới đường thẳng C D, nằm ngoài màn hình LED: lắp mành đèn sao băng vàng với đơn giá "
             "sáu triệu đồng trên một mét vuông.", 0.32),
    ("s1_6", "Phần vòm trên, giữa parabol P và đường thẳng C D: lắp cụm đèn laser Countdown với đơn giá "
             "mười triệu đồng trên một mét vuông.", 0.32),
    ("s1_7", "Đơn giá ba khu vực tạo thành cấp số cộng đẹp mắt: hai, sáu, mười triệu đồng trên một mét vuông.", 0.32),
    ("s1_8", "Hỏi tổng chi phí thi công toàn bộ mặt cổng chào nhỏ nhất bằng bao nhiêu triệu đồng? "
             "Làm tròn kết quả đến hàng đơn vị.", 0.72),
    ("s2_1", "Tóm tắt lại, cổng parabol rộng ba mươi tám mét, cao mười chín mét. Màn hình giá hai triệu, "
             "hai cánh bên giá sáu triệu, phần vòm trên giá mười triệu mỗi mét vuông.", 0.32),
    ("s2_2", "Màn hình hẹp thì hai cánh bên chiếm nhiều chỗ.", 0.32),
    ("s2_3", "Màn hình rộng thì phần vòm đắt nhất lại phình to.", 0.32),
    ("s2_4", "Ở giữa hai thái cực đó có một kích thước làm tổng chi phí nhỏ nhất. Ta đi tìm nó.", 0.72),
    ("s3_1", "Bước một, gắn hệ trục. Đặt gốc O tại trung điểm của chân cổng, trục tung đi qua đỉnh vòm.", 0.32),
    ("s3_2", "Parabol có đỉnh là điểm không, mười chín, nên phương trình có dạng y bằng mười chín trừ k x bình phương.", 0.32),
    ("s3_3", "Chân cổng rộng ba mươi tám mét nên parabol đi qua điểm mười chín, không. "
             "Thay vào, ta được k bằng một phần mười chín.", 0.32),
    ("s3_4", "Vậy parabol có phương trình y bằng mười chín trừ x bình phương phần mười chín.", 0.72),
    ("s3_5", "Bước hai, tính diện tích. Gọi t là nửa chiều rộng màn hình, t nằm giữa không và mười chín.", 0.32),
    ("s3_6", "Điểm C có hoành độ t và nằm trên parabol, nên chiều cao màn hình là mười chín trừ t bình phương phần mười chín.", 0.32),
    ("s3_7", "Diện tích màn hình bằng hai t nhân chiều cao, được ba mươi tám t trừ hai t mũ ba phần mười chín.", 0.72),
    ("s3_8", "Phần vòm nằm giữa parabol và đường thẳng C D, nên ta lấy tích phân từ trừ t đến t của parabol trừ đường thẳng.", 0.32),
    ("s3_9", "Rút gọn rồi tính, diện tích vòm bằng bốn t mũ ba phần năm mươi bảy.", 0.32),
    ("s3_10", "Diện tích cả cổng là tích phân từ trừ mười chín đến mười chín, bằng một nghìn bốn trăm bốn mươi bốn phần ba.", 0.72),
    ("s3_11", "Bước ba, lập hàm chi phí. Ba mức giá hai, sáu, mười cách đều nhau, nên ta lấy giá sáu làm chuẩn cho cả cổng.", 0.32),
    ("s3_12", "Màn hình chỉ giá hai, nên bớt đi bốn. Phần vòm giá mười, nên cộng thêm bốn. "
              "Nhờ vậy không cần tính diện tích hai cánh bên.", 0.72),
    ("s3_13", "Thay các diện tích vừa tìm vào. Sáu lần diện tích cổng bằng hai nghìn tám trăm tám mươi tám.", 0.32),
    ("s3_14", "Thu gọn lại, T của t bằng hai nghìn tám trăm tám mươi tám, trừ một trăm năm mươi hai t, "
              "cộng bốn mươi t mũ ba phần năm mươi bảy.", 0.72),
    ("s4_1", "Bước bốn, tìm giá trị nhỏ nhất. Đạo hàm của T bằng trừ một trăm năm mươi hai cộng bốn mươi t bình phương phần mười chín.", 0.32),
    ("s4_2", "Cho đạo hàm bằng không, t bình phương bằng ba trăm sáu mươi mốt phần năm, "
             "suy ra t bằng mười chín phần căn năm, xấp xỉ tám phẩy năm mét.", 0.32),
    ("s4_3", "Trước giá trị này hàm giảm, sau giá trị này hàm tăng, nên đây đúng là điểm thấp nhất của đồ thị.", 0.72),
    ("s4_4", "Bước năm, thay số. Tại đó, bốn mươi t bình phương phần mười chín bằng một trăm năm mươi hai, "
             "nên số hạng bậc ba rút gọn còn một trăm năm mươi hai t phần ba.", 0.32),
    ("s4_5", "Chi phí nhỏ nhất bằng hai nghìn tám trăm tám mươi tám trừ hai phần ba của một trăm năm mươi hai t.", 0.32),
    ("s4_6", "Thay t bằng mười chín phần căn năm, ta được hai nghìn tám trăm tám mươi tám "
             "trừ năm nghìn bảy trăm bảy mươi sáu phần ba căn năm.", 0.72),
    ("s5_1", "Trước khi bấm máy, nhìn lại cách nghĩ. Có nhiều vùng giá khác nhau thì chọn một ẩn, "
             "rồi viết mọi diện tích theo ẩn đó.", 0.32),
    ("s5_2", "Các mức giá cách đều thì lấy giá ở giữa làm chuẩn, phần rẻ hơn thì bớt, phần đắt hơn thì cộng.", 0.32),
    ("s5_3", "Và đừng vội chọn màn hình lớn nhất. Hãy để đạo hàm trả lời.", 0.72),
    ("s6_1", "Bây giờ bấm máy. Chi phí nhỏ nhất xấp xỉ hai nghìn không trăm hai mươi sáu phẩy chín sáu triệu đồng.", 0.32),
    ("s6_2", "Làm tròn đến hàng đơn vị.", 0.2),
    ("s6_3", "Đáp số chính là hai nghìn không trăm hai mươi bảy!", 0.72),
    ("s6_4", "Chúc các bạn một năm mới hai nghìn không trăm hai mươi bảy thật bùng nổ, học giỏi, "
             "thi đỗ nguyện vọng một. Hẹn gặp lại trên kênh Ga Toán Học!", 0.3),
]
SEGMENTS = [(i, t) for i, t, _ in SCRIPT]
PAUSE = {i: p for i, _, p in SCRIPT}
COUNT_HOLD = 3.0        # dừng nhịp 3 giây cuối năm 2026 trước khi hiện 2027
KENH = "Ga Toán Học"    # tên kênh ở màn hình kết

# ---------------------------------------------------------------- toán: kiểm trước khi dựng
HW = 19.0                              # nửa chân cổng = chiều cao (m)
T0 = 19 / np.sqrt(5)


def f(x):
    return 19 - x * x / 19


def cost(t):
    return 2888 - 152 * t + 40 * t ** 3 / 57


def _check_math():
    assert abs(f(19)) < 1e-12 and f(0) == 19
    for t in (3.0, T0, 10.0, 15.0):
        xs = np.linspace(-19, 19, 400001)
        y, inside = f(xs), np.abs(xs) < t
        rate = np.where(inside, 2 * f(t) + 10 * (y - f(t)), 6 * y)
        assert abs(np.sum((rate[1:] + rate[:-1]) / 2) * (xs[1] - xs[0]) - cost(t)) < 0.2
    ts = np.linspace(0.01, 18.99, 200001)
    assert abs(ts[np.argmin(cost(ts))] - T0) < 1e-3
    assert abs(cost(T0) - (2888 - 5776 / (3 * np.sqrt(5)))) < 1e-9
    assert 2026.96 <= cost(T0) < 2026.97 and round(cost(T0)) == 2027
    assert cost(19 / np.sqrt(3)) > cost(T0) + 100      # màn hình diện tích lớn nhất KHÔNG rẻ nhất


_check_math()

GOLD, RED, SKY = ORANGE, PINK, BLUE
INK = TEXT_MAIN
CARD = "#0D1638"


# ---------------------------------------------------------------- lớp nền đêm Countdown
SEG7 = {"0": "abcdef", "1": "bc", "2": "abged", "3": "abgcd", "4": "fgbc", "5": "afgcd", "6": "afgedc",
        "7": "abc", "8": "abcdefg", "9": "abcdfg"}


def seg7_polys(text, h):
    """Đa giác các vạch LED 7 đoạn của chuỗi số (gốc ở góc dưới trái); trả (list đa giác, bề rộng)."""
    w, th, gap = 0.54 * h, 0.13 * h, 0.2 * h
    polys, x = [], 0.0
    hs = lambda x0, y: [(x0 + .05 * h, y), (x0 + .05 * h + th / 2, y + th / 2), (x0 + w - .05 * h - th / 2, y + th / 2),
                        (x0 + w - .05 * h, y), (x0 + w - .05 * h - th / 2, y - th / 2), (x0 + .05 * h + th / 2, y - th / 2)]
    vs = lambda xc, y0, y1: [(xc, y0 + .03 * h), (xc + th / 2, y0 + .03 * h + th / 2), (xc + th / 2, y1 - .03 * h - th / 2),
                             (xc, y1 - .03 * h), (xc - th / 2, y1 - .03 * h - th / 2), (xc - th / 2, y0 + .03 * h + th / 2)]
    lo, mid, hi = th / 2, h / 2, h - th / 2
    for ch in text:
        if ch == ":":
            for y in (0.3 * h, 0.7 * h):
                r = th * 0.55
                polys.append([(x + r - r, y - r), (x + 2 * r, y - r), (x + 2 * r, y + r), (x, y + r)])
            x += 1.1 * th + gap
            continue
        seg = {"a": hs(x, hi), "g": hs(x, mid), "d": hs(x, lo), "f": vs(x + th / 2, mid, hi), "b": vs(x + w - th / 2, mid, hi),
               "e": vs(x + th / 2, lo, mid), "c": vs(x + w - th / 2, lo, mid)}
        polys += [seg[s] for s in SEG7[ch]]
        x += w + gap
    return polys, x - gap


def seg7_mob(text, height, color=GOLD):
    polys, w = seg7_polys(text, height)
    return VGroup(*[Polygon(*[(px - w / 2, py - height / 2, 0) for px, py in p], stroke_width=0,
                            fill_color=color, fill_opacity=1) for p in polys])


class NightFX:
    """Nền động ghép SAU nội dung: trời đêm, phố, laser, bụi vàng, pháo hoa, đồng hồ đếm ngược."""
    LW, LH = 540, 960
    PAL = [(1.0, .78, .25), (1.0, .36, .30), (1.0, .90, .62), (1.0, .58, .22), (.50, .74, 1.0)]

    def __init__(self, width, height, fps, reveal_time):
        self.W, self.H, self.fps = width, height, fps
        self.reveal = reveal_time
        self.revealed = None                  # thời điểm thật sự hiện 2027
        self.freeze_from = None               # thời điểm nín thở
        self.n = 0
        self.keys = {"amb": [(0, 1.0)], "laser": [(0, 1.0)], "bloom": [(0, 0.0)]}
        rng = np.random.default_rng(2027)
        self.dust = np.column_stack([rng.uniform(0, 1, 130), rng.uniform(0, 1, 130), rng.uniform(.35, 1, 130),
                                     rng.uniform(0, 6.28, 130), rng.uniform(.006, .022, 130)])
        self.bursts = []
        t = 5.0
        while t < 900:                        # pháo hoa nền thưa, xa
            self.burst(t, rng.uniform(-3.9, 3.9), rng.uniform(1.5, 5.6), rng.uniform(1.0, 1.7), .62, int(rng.integers(5)), amb=True)
            t += rng.uniform(1.5, 2.6)
        self.base = self._base(rng)
        self.clock_cache = {}
        yy, xx = np.mgrid[0:self.LH // 2, 0:self.LW // 2]
        self.gx = (xx + .5) / (self.LW // 2) * 9 - 4.5
        self.gy = 8 - (yy + .5) / (self.LH // 2) * 16
        self.pool = ThreadPoolExecutor(os.cpu_count() or 2)

    # -- điều khiển
    def key(self, name, t, value, ramp=0.6):
        ks = self.keys[name]
        ks += [(t, self.val(name, t)), (t + ramp, value)]

    def val(self, name, t):
        ks = self.keys[name]
        return float(np.interp(t, [k[0] for k in ks], [k[1] for k in ks]))

    def burst(self, t, x, y, r, power=1.0, pal=0, amb=False, n=None):
        rng = np.random.default_rng(int(t * 1000) + int((x + 9) * 100))
        n = n or int(60 + 45 * r)
        v = rng.normal(size=(n, 3))
        v /= np.linalg.norm(v, axis=1)[:, None]
        v *= rng.uniform(.82, 1.0, n)[:, None]
        self.bursts.append(dict(t=t, x=x, y=y, r=r, p=power, c=np.array(self.PAL[pal]), v=v[:, :2], amb=amb,
                                ph=rng.uniform(0, 6.28, n), life=rng.uniform(1.5, 2.3, n)))

    # -- nền tĩnh
    def _base(self, rng):
        W, H = self.W, self.H
        y = np.linspace(0, 1, H)[:, None]
        stops = [0, .45, .80, .93, 1]
        cols = np.array([[5, 9, 30], [9, 17, 50], [20, 20, 62], [58, 26, 58], [30, 14, 36]], float)
        img = np.stack([np.interp(y[:, 0], stops, cols[:, c]) for c in range(3)], -1)[:, None, :].repeat(W, 1)
        k = H / 960
        for _ in range(110):                  # sao xa
            sx, sy = int(rng.integers(W)), int(rng.integers(int(H * .7)))
            r = max(1, int(round(k * .8)))
            img[sy:sy + r, sx:sx + r] += rng.uniform(25, 95)
        logo = Image.open(CENTER_WM_PATH).convert("RGBA")
        lw = int(W * CENTER_WM_WIDTH / FRAME_W)
        logo = np.asarray(logo.resize((lw, int(logo.height * lw / logo.width))), float)
        a = logo[..., 3:] / 255 * CENTER_WM_OPACITY
        y0, x0 = (H - logo.shape[0]) // 2, (W - lw) // 2
        reg = img[y0:y0 + logo.shape[0], x0:x0 + lw]
        reg += logo[..., :3] * a                  # cộng sáng để không thành vệt tối trên nền đêm
        # phố đêm
        pil = Image.fromarray(np.clip(img + rng.uniform(-.8, .8, (H, W, 1)), 0, 255).astype(np.uint8))
        d = ImageDraw.Draw(pil)
        u = W / 9
        py = lambda yy: (8 - yy) * u
        x = -4.6
        while x < 4.6:
            w, h = rng.uniform(.34, .72), rng.uniform(.35, .95)
            d.rectangle([(x + 4.5) * u, py(-8 + h), (x + w + 4.5) * u, H], fill=(6, 8, 24))
            for wy in np.arange(-7.94, -8 + h - .08, .13):
                for wx in np.arange(x + .07, x + w - .07, .12):
                    if rng.random() < .33:
                        c = (150, 112, 48) if rng.random() < .8 else (120, 60, 56)
                        d.rectangle([(wx + 4.5) * u, py(wy + .05), (wx + .045 + 4.5) * u, py(wy)], fill=c)
            x += w + rng.uniform(.0, .05)
        return np.asarray(pil)

    # -- hạt sáng
    def _splat(self, acc, px, py, col):
        ix, iy = np.floor(px).astype(int), np.floor(py).astype(int)
        fx, fy = px - ix, py - iy
        for dx, dy, w in ((0, 0, (1 - fx) * (1 - fy)), (1, 0, fx * (1 - fy)), (0, 1, (1 - fx) * fy), (1, 1, fx * fy)):
            jx, jy = ix + dx, iy + dy
            ok = (jx >= 0) & (jx < self.LW) & (jy >= 0) & (jy < self.LH)
            idx = jy[ok] * self.LW + jx[ok]
            for c in range(3):
                acc[c] += np.bincount(idx, w[ok] * col[ok, c], minlength=self.LW * self.LH)

    def light(self, t):
        """Ánh sáng cộng thêm (LH, LW, 3) float 0..255 tại thời điểm t."""
        P, C = [], []
        s = self.LW / 9
        amb = self.val("amb", t)
        for b in self.bursts:
            tau = t - b["t"]
            if not -.7 < tau < 2.4:
                continue
            k = b["p"] * (amb if b["amb"] else 1.0)
            if k < .02:
                continue
            if tau < 0:                       # vệt bay lên
                if b["amb"]:
                    continue
                for j in range(14):
                    q = 1 - (-tau + j * .018) / .7
                    if q > 0:
                        e = 1 - (1 - q) ** 2
                        P.append([[b["x"], b["y"] - (b["y"] + 7) * (1 - e)]])
                        C.append([b["c"] * 300 * k * (1 - j / 14)])
                continue
            for j in range(9):                # vệt đuôi
                tj = tau - j * .035
                if tj < 0:
                    break
                e = 1 - np.exp(-2.6 * tj)
                pos = np.column_stack([b["x"] + b["r"] * 1.25 * b["v"][:, 0] * e,
                                       b["y"] + b["r"] * 1.25 * b["v"][:, 1] * e - .17 * b["r"] * tj ** 2])
                fade = np.clip(1 - tau / b["life"], 0, 1) ** 1.3
                tw = .72 + .28 * np.sin(b["ph"] + 24 * tau) if tau > .7 else 1.0
                lum = 330 * k * fade * tw * (1 - j / 9) ** 1.5
                mix = np.exp(-5 * tau)        # lúc mới nở ngả trắng
                if b["amb"]:
                    lum, mix = lum * np.clip(tau / .45, 0, 1) ** 1.5, 0.0
                else:
                    lum = lum * np.clip(.22 + tau * 2.4, 0, 1)
                P.append(pos)
                C.append((b["c"] * (1 - mix) + mix)[None, :] * lum[:, None])
        d = self.dust
        dx = (d[:, 0] + .012 * np.sin(t * .5 + d[:, 3])) * 9 - 4.5
        dy = ((d[:, 1] + d[:, 4] * t) % 1) * 16 - 8
        tw = d[:, 2] * (.35 + .65 * np.sin(t * 1.7 * d[:, 2] + d[:, 3]) ** 2)
        P.append(np.column_stack([dx, dy]))
        C.append(np.array([255, 205, 105.])[None, :] * tw[:, None] * (.9 + 1.2 * self.val("bloom", t)))
        P, C = np.vstack(P), np.vstack(C)
        acc = np.zeros((3, self.LH * self.LW))
        self._splat(acc, (P[:, 0] + 4.5) * s, (8 - P[:, 1]) * s, C)
        acc = acc.reshape(3, self.LH, self.LW).astype(np.float32)
        out = np.empty((self.LH, self.LW, 3), np.float32)
        lo = acc.reshape(3, self.LH // 4, 4, self.LW // 4, 4).mean((2, 4))
        las = self._laser(t)
        for c in range(3):
            up = lambda m: np.asarray(Image.fromarray(m).resize((self.LW, self.LH), Image.BILINEAR))
            out[..., c] = gaussian_filter(acc[c], .62) * 1.35 + up(gaussian_filter(lo[c], 2.2) * 5.5)
            if las is not None:
                out[..., c] += up(las[c])
        return out

    def _sweep(self, t):
        """Góc quét: nhanh ở cảnh mở đầu và cao trào, thật chậm trong lúc giảng."""
        a = min(t, 5.0) + .3 * max(0.0, t - 5.0)
        return a + (.9 * max(0.0, t - self.revealed) if self.revealed is not None else 0)

    def _laser(self, t):
        k = self.val("laser", t)
        if k < .01:
            return None
        res = np.zeros((3,) + self.gx.shape, np.float32)
        beams = [(-3.6, 78, 13, .33, 0), (-3.1, 62, 11, .27, 1), (3.6, 102, 13, .31, 0), (3.1, 118, 11, .25, 1),
                 (-1.2, 97, 16, .21, 4), (1.2, 83, 16, .23, 2)]
        for x0, a0, da, w, c in beams:
            a = np.radians(a0 + da * np.sin(w * self._sweep(t) + x0))
            dx, dy = self.gx - x0, self.gy + 7.3
            along = dx * np.cos(a) + dy * np.sin(a)
            perp = np.abs(dx * np.sin(a) - dy * np.cos(a))
            wd = .026 + .011 * np.clip(along, 0, None)
            I = np.where(along > 0, np.exp(-(perp / wd) ** 2) * np.exp(-along / 7.5), 0) * 46 * k
            for ch in range(3):
                res[ch] += (I * self.PAL[c][ch]).astype(np.float32)
        return res

    # -- đồng hồ
    def _clock(self, t):
        if self.revealed is not None and t >= self.revealed:
            text, date, hot = "00:00", "01/01/2027", True
        else:
            rem = max(1, int(np.ceil(self.reveal - t - 1e-6)))
            if self.freeze_from is not None and t >= self.freeze_from:
                rem = max(1, int(np.ceil(self.freeze_from + COUNT_HOLD - t - 1e-6)))
            sec = 86400 - rem
            text, date, hot = f"{sec // 3600:02d}:{sec // 60 % 60:02d}:{sec % 60:02d}", "31/12/2026", False
        hit = self.clock_cache.get(text)
        if hit is None:
            u = self.W / 9
            lay = Image.new("RGBA", (self.W * 2, int(1.0 * u) * 2), (0, 0, 0, 0))
            d = ImageDraw.Draw(lay)
            h1, h2 = (.40, .24) if hot else (.32, .20)
            p1, w1 = seg7_polys(text, h1)
            p2, w2, x = [], 0, 0
            for k, grp in enumerate(date.split("/")):       # ngày: các cụm số cách nhau bằng gạch chéo
                ps, w = seg7_polys(grp, h2)
                p2 += [[(a + x, b) for a, b in p] for p in ps]
                x += w
                if k < 2:
                    p2.append([(x + .07, 0), (x + .10, 0), (x + .18, h2), (x + .15, h2)])
                    x += .26
            w2 = x
            gap = .58
            x0 = 4.5 - (w1 + gap + w2) / 2
            yc = .5
            D = lambda ps, ox, h, col: [d.polygon([((ox + a) * u * 2, (yc + h / 2 - b) * u * 2) for a, b in p], fill=col) for p in ps]
            D(p1, x0, h1, (255, 205, 80, 255))
            d.rectangle([(x0 + w1 + gap / 2 - .11) * u * 2, (yc - .014) * u * 2, (x0 + w1 + gap / 2 + .11) * u * 2, (yc + .014) * u * 2],
                        fill=(214, 184, 120, 255))
            D(p2, x0 + w1 + gap, h2, (255, 120, 104, 255))
            arr = np.asarray(lay.resize((self.W, lay.height // 2), Image.LANCZOS), np.float32)
            col, a = arr[..., :3], arr[..., 3:] / 255
            g = np.stack([gaussian_filter(col[..., c] * a[..., 0], .055 * u) for c in range(3)], -1)
            self.clock_cache = {text: (col * a + g * (1.1 if hot else .6), a)}
            return col * a + g * (1.1 if hot else .6), a
        return hit

    def _tick(self, t):
        """Nền chạy 30 hình/giây trong lúc giảng (nhẹ file, chữ vẫn 60), đủ 60 ở cảnh mở đầu và cao trào."""
        return t if self.val("bloom", t) > .02 else np.floor(t * 30 + 1e-6) / 30

    # -- ghép
    def frames(self, rgba, count):
        content = rgba[..., :3].astype(np.uint16)
        alpha = rgba[..., 3]
        inv = (255 - alpha.astype(np.uint16))[..., None]
        W, H = self.W, self.H
        small = np.asarray(Image.fromarray(alpha).resize((self.LW // 4, self.LH // 4), Image.BOX), np.float32) / 255
        veil = 1 - .80 * np.clip(gaussian_filter(small, 3.0) * 5.0, 0, 1)     # dịu pháo hoa quanh chữ
        veil = np.asarray(Image.fromarray(veil.astype(np.float32)).resize((self.LW, self.LH), Image.BILINEAR))[..., None]
        sm = np.asarray(Image.fromarray(rgba[..., :3]).resize((self.LW // 2, self.LH // 2), Image.BOX), np.float32)
        sm = np.stack([gaussian_filter(sm[..., c], 9) * 1.1 + gaussian_filter(sm[..., c], 3) * .5 for c in range(3)], -1)
        bloom_src = np.asarray(Image.fromarray(np.clip(sm, 0, 255).astype(np.uint8)).resize((self.LW, self.LH), Image.BILINEAR), np.float32)

        def one(t):
            bl = self.val("bloom", t)
            v = veil + (1 - veil) * min(1, bl) * .45
            L = np.minimum(self.light(t) * v, 24 + 231 * np.clip((v - .2) / .8, 0, 1) ** 2)
            if bl > .01:
                L = L + bloom_src * bl
            Lu = Image.fromarray(np.clip(L, 0, 255).astype(np.uint8))
            if (W, H) != (self.LW, self.LH):
                Lu = Lu.resize((W, H), Image.BILINEAR)
            bg = np.minimum(self.base.astype(np.uint16) + np.asarray(Lu), 255)
            ck, ca = self._clock(t)
            y0 = int((8 + 6.58) / 16 * H) - ck.shape[0] // 2
            reg = bg[y0:y0 + ck.shape[0]].astype(np.float32)
            bg[y0:y0 + ck.shape[0]] = np.clip(reg * (1 - ca) + ck, 0, 255).astype(np.uint16)
            out = np.empty((H, W, 4), np.uint8)
            out[..., :3] = np.minimum(content + (bg * inv + 127) // 255, 255)
            out[..., 3] = 255
            return out

        while count > 0:                      # đoạn tĩnh: nhiều khung cùng nội dung, ghép song song
            k = min(count, 8)
            ts = [self._tick((self.n + i) / self.fps) for i in range(k)]
            self.n += k
            count -= k
            uniq = sorted(set(ts))
            done = dict(zip(uniq, [one(uniq[0])] if len(uniq) == 1 else self.pool.map(one, uniq)))
            yield from (done[x].copy() for x in ts)


# ---------------------------------------------------------------- hình cổng chào
def T(s, c=INK):
    return ("t", s, c)


def M_(s, c=INK):
    return ("m", s, c)


def row(*parts, size=28):
    return make_inline_row(list(parts), text_size=size)


class Gate:
    """Cổng parabol tỉ lệ thật: s đơn vị màn hình cho 1 m, gốc là trung điểm chân cổng."""

    def __init__(self, s, ox=0.0, oy=0.0):
        self.s, self.o = s, np.array([ox, oy, 0.0])

    def p(self, x, y):
        return self.o + self.s * np.array([x, y, 0.0])

    def arc(self, a, b, n=90):
        return [self.p(x, f(x)) for x in np.linspace(a, b, n)]

    def parts(self, t, op=(.62, .42, .62), width=5.0):
        """(màn hình, cánh, vòm, đường CD, parabol, mặt đất)"""
        h = f(t)
        k = dict(stroke_width=0)
        led = Polygon(self.p(-t, 0), self.p(t, 0), self.p(t, h), self.p(-t, h), fill_color=BLUE_FILL, fill_opacity=op[0],
                      stroke_color=SKY, stroke_width=2.6)
        wing = VGroup(Polygon(self.p(-19, 0), *self.arc(-19, -t), self.p(-t, 0), fill_color=ORANGE_FILL, fill_opacity=op[1], **k),
                      Polygon(self.p(19, 0), *self.arc(19, t), self.p(t, 0), fill_color=ORANGE_FILL, fill_opacity=op[1], **k))
        dome = Polygon(*self.arc(-t, t), fill_color=PINK_FILL, fill_opacity=op[2], stroke_color=RED, stroke_width=1.6)
        curve = VMobject(stroke_color=GOLD, stroke_width=width).set_points_as_corners(self.arc(-19, 19, 220))
        ground = Line(self.p(-19, 0), self.p(19, 0), color=INK, stroke_width=max(1.4, width * .55))
        return VGroup(wing, dome, led, curve, ground)

    def bulbs(self, r=.045):
        """Bóng đèn cách đều theo độ dài cung."""
        pts = np.array(self.arc(-19, 19, 800))
        L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]
        return VGroup(*[Dot(np.array([np.interp(q, L, pts[:, c]) for c in range(3)]), radius=r, color="#FFF3C4")
                        for q in np.linspace(0, L[-1], 31)])

    def price_pos(self, t):
        xw = t + (19 - t) * .36
        return (self.p(0, f(t) * .5), self.p(-xw, f(xw) * .42), self.p(xw, f(xw) * .42), self.p(0, (19 + f(t)) / 2 - .15))


def dim(p1, p2, tex, side, color=TEXT_SUB, size=30):
    """Mũi tên kích thước mảnh + nhãn đặt lệch hẳn sang một bên (không cần ô nền)."""
    a = DoubleArrow(p1, p2, buff=0, color=color, stroke_width=2, tip_length=.14, max_tip_length_to_length_ratio=.3)
    return VGroup(a, MathTex(tex, font_size=size, color=color).next_to(a, side, buff=.12))


def go_through(tracker, values, run_time):
    """Cho tracker chạy mượt lần lượt qua các giá trị."""
    def upd(m, a):
        k = min(int(a * (len(values) - 1)), len(values) - 2)
        m.set_value(values[k] + (values[k + 1] - values[k]) * smooth(a * (len(values) - 1) - k))
    return UpdateFromAlphaFunc(tracker, upd, run_time=run_time, rate_func=linear)


class CongCountdown2027Scene(StudioMathScene):
    # ------------------------------------------------------------ hạ tầng nền
    def setup(self):
        super().setup()
        self.remove(self.background, self.center_watermark)     # thay bằng lớp NightFX (đã in sẵn logo chìm)
        cam = self.renderer.camera
        cam.background[:] = 0                                   # nội dung xuất trên nền trong suốt
        reveal = COUNT_HOLD
        for sid, _, p in SCRIPT:
            if sid == "s6_3":
                break
            reveal += float(self.segments[sid]["duration"]) + p
        self.fx = NightFX(config.pixel_width, config.pixel_height, config.frame_rate, reveal)
        raw_add = self.renderer.add_frame

        def add_frame(frame, num_frames=1):
            for out in self.fx.frames(frame, num_frames):
                raw_add(out)
        self.renderer.add_frame = add_frame

    @property
    def now(self):
        return self.fx.n / self.fx.fps

    def say(self, sid, *anims, max_anim=1.45):
        self.speak(sid, *anims, pause=PAUSE[sid], max_anim=max_anim)

    def sfx(self, name, samples, gain=0.0):
        """Ghi hiệu ứng âm thanh tự tổng hợp rồi chèn vào thời điểm hiện tại."""
        import wave
        path = self.audio_dir / f"sfx_{name}.wav"
        with wave.open(str(path), "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(48000)
            w.writeframes((np.clip(samples, -1, 1) * 32000).astype("<i2").tobytes())
        self.add_sound(str(path), gain=gain)

    @staticmethod
    def snd_tick(freq=1250):
        t = np.arange(int(.16 * 48000)) / 48000
        return .38 * np.sin(2 * np.pi * freq * t) * np.exp(-t * 38)

    @staticmethod
    def snd_fireworks(length=7.0, shots=9, seed=1):
        rng = np.random.default_rng(seed)
        out = np.zeros(int(length * 48000))
        for k in range(shots):
            st = 0 if k == 0 else rng.uniform(.25, length - 2.2)
            n = int(2.0 * 48000)
            t = np.arange(n) / 48000
            boom = np.sin(2 * np.pi * (78 * t - 14 * t ** 2)) * np.exp(-t * 6) * .55
            noise = np.cumsum(rng.normal(size=n))
            noise -= np.convolve(noise, np.ones(480) / 480, "same")
            noise = noise / np.abs(noise).max() * np.exp(-t * 5) * .5
            crack = (rng.random(n) > .9985) * rng.uniform(.2, 1, n) * np.exp(-((t - .75) / .4) ** 2)
            crack = np.convolve(crack, np.exp(-np.arange(220) / 38) * rng.normal(size=220), "same") * .11
            i = int(st * 48000)
            out[i:i + n] += (boom + noise + crack) * (1 if k == 0 else rng.uniform(.25, .55))
        out *= .5 / np.abs(out).max()
        out[-24000:] *= np.linspace(1, 0, 24000)
        return out

    # ------------------------------------------------------------ cảnh mở đầu
    def cold_open(self):
        g = Gate(.1815, 0, .75)
        t = ValueTracker(10.3)               # không cho số tiền lộ đáp số 2027
        digits = seg7_mob("00:00", 1.0)

        def scene():
            v = t.get_value()
            led = digits.copy()
            led.scale(min(2 * v * g.s * .74 / led.width, f(v) * g.s * .5 / led.height)).move_to(g.p(0, f(v) / 2))
            return VGroup(g.parts(v, op=(.38, .50, .72), width=7), led)
        art = always_redraw(scene)
        bulbs = g.bulbs()
        money = Integer(int(round(cost(10.3))), font_size=92, color=GOLD, group_with_commas=False)
        unit = make_inline_row([T("triệu đồng", TEXT_SUB)], text_size=32)

        def place():
            unit.move_to([0, 0, 0]).next_to(money, RIGHT, buff=.28).align_to(money, DOWN)
            VGroup(money, unit).move_to([0, -1.75, 0])
        place()

        def upd(m):
            m.set_value(round(cost(t.get_value())))
            m.move_to([-1.15, -1.75, 0])
        money.add_updater(upd)
        upd(money)
        unit.next_to(money, RIGHT, buff=.3).align_to(money, DOWN)
        q = make_inline_row([T("Chi phí nhỏ nhất là bao nhiêu?")], text_size=34, weight=BOLD)
        q.move_to([0, -3.15, 0])
        sub = make_inline_row([T("Màn hình lớn nhất chưa chắc rẻ nhất.", TEXT_SUB)], text_size=27)
        sub.next_to(q, DOWN, buff=.34)
        qm = MathTex(r"\boldsymbol{?}", font_size=120, color=GOLD).move_to([-1.15, -1.75, 0])
        self.assert_layout_safe(VGroup(art, bulbs), "vung2", "hook_cong")
        self.assert_layout_safe(VGroup(money, unit, q, sub), "vung3", "hook_chu")
        self.fx.keys["bloom"] = [(0, .5)]
        self.fx.keys["laser"] = [(0, 2.6)]
        for k, (bt, x, y, r, c) in enumerate([(-.55, -2.5, 5.9, 1.5, 0), (-.4, 2.3, 5.3, 1.35, 1), (.9, .2, 6.3, 1.4, 2),
                                              (1.9, -3.0, 4.9, 1.3, 1), (2.7, 3.0, 5.9, 1.5, 0), (3.6, -1.2, 6.2, 1.3, 3)]):
            self.fx.burst(bt, x, y, r, .95, c)
        self.add(art, bulbs, money, unit)
        self.say("s1_0", Succession(
            go_through(t, [10.3, 15.5, 10.3], 2.15),
            AnimationGroup(FadeOut(money, scale=.6), FadeIn(qm, scale=1.7), run_time=.4),
            AnimationGroup(smooth_write(q), smooth_reveal(sub), run_time=.7),
        ), max_anim=3.25)
        money.clear_updaters()
        self.mark_qa("hoi1_hook")
        self.remove(art)
        still = scene()
        self.add(still, bulbs)
        return VGroup(still, bulbs), VGroup(qm, unit, q, sub)

    def stack(self, paras, gaps):
        top = Z2_STAGE[1] - .12
        for p, gp in zip(paras, gaps):
            p.shift([0, top - p.get_top()[1], 0])
            top = p.get_bottom()[1] - gp
        return VGroup(*paras)

    @staticmethod
    def focus(page, keep):
        return AnimationGroup(*[p.animate.set_opacity(1.0 if p is keep else .28) for p in page])

    # ------------------------------------------------------------ kịch bản
    def construct(self):
        mini, hook_text = self.cold_open()
        title = make_title("Cổng chào 2027")
        step = make_step_label("Đề bài · trang 1/2")
        tgt = mini.copy().scale(.72 / mini.height).move_to([3.18, 6.48, 0])
        for m in tgt.family_members_with_points():
            m.set_stroke(width=m.get_stroke_width() * .3)
        if tgt.get_left()[0] < title[0].get_right()[0] + .15:
            raise ValueError(f"cổng thu nhỏ đè tiêu đề {tgt.get_left()[0]:.2f} {title[0].get_right()[0]:.2f}")
        if tgt.get_top()[1] > self.watermark.get_bottom()[1] - .06 or tgt.get_bottom()[1] < HEADER_RULE_Y + .05:
            raise ValueError("cổng thu nhỏ đè huy hiệu / đường kẻ")
        self.fx.key("bloom", self.now, 0.0, .9)
        self.fx.key("laser", self.now, .45, .9)
        self.say("s1_1", FadeOut(hook_text, shift=DOWN * .2), Transform(mini, tgt), smooth_write(title), smooth_reveal(step),
                 max_anim=1.8)

        def new_step(text):
            nonlocal step
            old, step = step, make_step_label(text)
            return AnimationGroup(FadeOut(old, shift=UP * .08), smooth_reveal(step))

        # ================= HỒI 1: ĐỀ BÀI =================
        kw = dict(text_size=27, pitch=.56)
        m2 = r"\mathrm{m^2}"
        p1 = make_paragraph([T("Tại quảng trường trung tâm, ban tổ chức đại nhạc hội"), ("b", "Countdown đón Tết Dương lịch 01/01/2027"),
                             T("dựng một cổng chào sân khấu có mặt tiền dạng hình phẳng giới hạn bởi mặt đất và một"),
                             ("b", "đường parabol"), M_("(P)"), T("đối xứng qua trục thẳng đứng. Chân cổng rộng"),
                             M_(r"38\ \mathrm{m},"), T("đỉnh vòm cao"), M_(r"19\ \mathrm{m}"), T("so với mặt đất.")], **kw)
        p2 = make_paragraph([T("Bên trong cổng, người ta lắp một"), ("b", "màn hình LED hình chữ nhật"), M_("ABCD"),
                             T("nội tiếp để đếm ngược tới khoảnh khắc"), T("00:00 – 01/01/2027"),
                             T("(cạnh đáy"), M_("AB"), T("nằm trên mặt đất, hai đỉnh"), M_("C, D"), T("nằm trên"), M_("(P))."),
                             T("Phần mặt cổng còn lại được đường thẳng"), M_("CD"), T("chia thành hai khu vực:")], **kw)
        page1 = self.stack([p1, p2], [.42, 0])
        self.assert_layout_safe(page1, "vung2_3", "de1")

        def bullet(parts):
            para = make_paragraph(parts, indent=.42, **kw)
            dot = Dot(radius=.05, color=GOLD).move_to([LEFT_COL_X + .14, para[0].get_center()[1], 0])
            return VGroup(dot, *para)
        p3 = bullet([("b", "Màn hình LED"), M_("(ABCD){:}"), T("đơn giá"), M_("2"), T("triệu đồng/m².")])
        p4 = bullet([("b", "Hai cánh bên"), T("(phần dưới đường thẳng"), M_("CD,"), T("nằm ngoài màn hình LED): lắp mành đèn sao băng vàng với đơn giá"),
                     M_("6"), T("triệu đồng/m².")])
        p5 = bullet([("b", "Phần vòm trên"), T("(giữa parabol"), M_("(P)"), T("và đường thẳng"), M_("CD){:}"),
                     T("lắp cụm đèn laser Countdown với đơn giá"), M_("10"), T("triệu đồng/m².")])
        p6 = make_paragraph([("i", "(Đơn giá"), M_("3"), ("i", "khu vực tạo thành cấp số cộng đẹp mắt:"), M_("2 - 6 - 10"),
                             ("i", "triệu đồng/m²)")], **kw)
        p7 = make_paragraph([T("Hỏi tổng chi phí thi công toàn bộ mặt cổng chào"), ("b", "nhỏ nhất"), T("bằng bao nhiêu"),
                             ("b", "triệu đồng?"), ("i", "(Làm tròn kết quả đến hàng đơn vị).")], **kw)
        page2 = self.stack([p3, p4, p5, p6, p7], [.34, .34, .34, .42, 0])
        self.assert_layout_safe(page2, "vung2_3", "de2")

        self.say("s1_2", Succession(smooth_write(page1, lag_ratio=.03, run_time=2.4), self.focus(page1, p1).set_run_time(.4)), max_anim=2.8)
        self.say("s1_3", self.focus(page1, p2))
        self.mark_qa("hoi1_de_trang1")
        self.say("s1_4", Succession(AnimationGroup(FadeOut(page1, shift=UP * .3), new_step("Đề bài · trang 2/2"), run_time=.5),
                                    smooth_write(page2, lag_ratio=.03, run_time=1.7), self.focus(page2, p3).set_run_time(.3)), max_anim=2.5)
        for sid, p in (("s1_5", p4), ("s1_6", p5), ("s1_7", p6), ("s1_8", p7)):
            self.say(sid, self.focus(page2, p))
        self.mark_qa("hoi1_de_trang2")

        # ================= HỒI 2: TÓM TẮT =================
        g = Gate(.1737, 0, 1.0)
        t = ValueTracker(10.0)
        op = [ValueTracker(v) for v in (.62, .42, .62)]
        prices = {"v": ("2", "6", "10")}

        def build():
            v = t.get_value()
            return g.parts(v, op=[o.get_value() for o in op])
        gate = always_redraw(build)

        def label_group(texts):
            labs = VGroup(MathTex(texts[0], font_size=46, color=INK), MathTex(texts[1], font_size=36, color=INK),
                          MathTex(texts[1], font_size=36, color=INK), MathTex(texts[2], font_size=30, color=INK))

            def upd(m):
                for l, pos in zip(m, g.price_pos(t.get_value())):
                    l.move_to(pos)
            labs.add_updater(upd)
            upd(labs)
            return labs
        price = label_group(prices["v"])
        names = VGroup(*[MathTex(c, font_size=34, color=INK) for c in "ABCD"])

        def upd_names(m):
            v, h = t.get_value(), f(t.get_value())
            m[0].next_to(g.p(-v, 0), DOWN, buff=.12)
            m[1].next_to(g.p(v, 0), DOWN, buff=.12)
            m[2].next_to(g.p(v, h), UR, buff=.08)
            m[3].next_to(g.p(-v, h), UL, buff=.08)
        names.add_updater(upd_names)
        upd_names(names)
        d38 = dim(g.p(-19, 0) + DOWN * .62, g.p(19, 0) + DOWN * .62, r"38\ \mathrm{m}", DOWN)
        d19 = dim(g.p(-19, 0) + LEFT * .28, g.p(-19, 19) + LEFT * .28, r"19\ \mathrm{m}", RIGHT)
        d19[1].shift(UP * .9)
        guide = DashedLine(g.p(-19, 19) + LEFT * .28, g.p(0, 19), color=TEXT_SUB, stroke_width=1.5, dash_length=.09)
        pin = make_pin_note([("t", "Đơn giá: triệu đồng trên"), ("m", m2)])
        self.assert_layout_safe(VGroup(gate, names, d38, d19, guide, pin), "vung2", "hinh")
        r1 = row(T("Màn hình hẹp: hai cánh giá"), M_("6", GOLD), T("chiếm nhiều chỗ."))
        r2 = row(T("Màn hình rộng: phần vòm giá"), M_("10", RED), T("phình to."))
        g2 = layout_left_column([r1, r2], top_y=-1.3, buff=.36)
        box = make_box(VGroup(row(T("Chọn kích thước màn hình thế nào")), row(T("để tổng chi phí nhỏ nhất?"))).arrange(DOWN, buff=.16),
                       border_color=GOLD, fill_color=CARD)
        box.move_to([0, -3.8, 0])
        for m, n in ((g2, "tomtat"), (box, "cauhoi")):
            self.assert_layout_safe(m, "vung3", n)
        self.say("s2_1", FadeOut(page2, shift=UP * .3), FadeOut(mini), new_step("Tóm tắt đề"), FadeIn(gate, shift=UP * .1),
                 LaggedStart(smooth_reveal(names), Create(d38), Create(guide), Create(d19), smooth_reveal(pin), smooth_reveal(price),
                             lag_ratio=.3), max_anim=3.0)
        self.say("s2_2", t.animate.set_value(6.6), smooth_write(r1), max_anim=1.9)
        self.say("s2_3", t.animate.set_value(12.8), smooth_write(r2), max_anim=1.9)
        self.say("s2_4", t.animate.set_value(10.0), smooth_reveal(box), max_anim=1.6)
        self.mark_qa("hoi2_tom_tat")

        # ================= BƯỚC 1: HỆ TRỤC =================
        ax = VGroup(Arrow(g.p(-19, 0) + LEFT * .3, g.p(19, 0) + RIGHT * .5, buff=0, stroke_width=2.4, color=TEXT_SUB, tip_length=.16,
                          max_tip_length_to_length_ratio=.2),
                    Arrow(g.p(0, 0) + DOWN * .35, g.p(0, 19) + UP * .85, buff=0, stroke_width=2.4, color=TEXT_SUB, tip_length=.16,
                          max_tip_length_to_length_ratio=.2))
        axl = VGroup(MathTex("x", font_size=32, color=TEXT_SUB).next_to(ax[0].get_end(), DOWN, buff=.12).shift(LEFT * .08),
                     MathTex("y", font_size=32, color=TEXT_SUB).next_to(ax[1].get_end(), RIGHT, buff=.12),
                     MathTex("O", font_size=32, color=TEXT_SUB).next_to(g.p(0, 0), DL, buff=.1))
        top = VGroup(Dot(g.p(0, 19), radius=.075, color=INK), MathTex("(0;19)", font_size=32, color=INK).next_to(g.p(0, 19), UR, buff=.12))
        foot = VGroup(Dot(g.p(19, 0), radius=.075, color=INK), MathTex("(19;0)", font_size=32, color=INK).next_to(g.p(19, 0), DOWN, buff=.14).shift(LEFT * .25))
        self.assert_layout_safe(VGroup(ax, axl, top, foot), "vung2", "truc")
        a1 = row(T("Đỉnh"), M_("(0;19)"), T("nên"), M_(r"(P){:}\ \ y = 19 - kx^2."))
        a2 = row(M_("(P)"), T("đi qua"), M_("(19;0)"), T("nên"), M_(r"19 - k \cdot 19^2 = 0"))
        a3 = row(M_(r"\Rightarrow\ k = \dfrac{19}{19^2} = \dfrac{1}{19}."))
        a4 = row(T("Vậy"), M_(r"(P){:}\ \ y = 19 - \dfrac{x^2}{19}.", GOLD))
        g31 = layout_left_column([a1, a2, a3, a4], top_y=-1.25, buff=.32)
        self.assert_layout_safe(g31, "vung3", "b1")
        self.say("s3_1", FadeOut(g2, shift=UP * .08), FadeOut(box), FadeOut(pin), FadeOut(price), FadeOut(names), FadeOut(VGroup(d38, d19, guide)),
                 new_step("Bước 1 · Gắn hệ trục"), *[o.animate.set_value(v) for o, v in zip(op, (.0, .22, .22))],
                 Create(ax), smooth_reveal(axl), max_anim=1.8)
        self.say("s3_2", FadeIn(top, scale=1.3), smooth_write(a1))
        self.say("s3_3", FadeIn(foot, scale=1.3), LaggedStart(smooth_write(a2), smooth_write(a3), lag_ratio=.9), max_anim=3.2)
        self.say("s3_4", smooth_write(a4))
        self.mark_qa("hoi3_buoc1")

        # ================= BƯỚC 2: DIỆN TÍCH =================
        tdim = dim(g.p(0, 0) + DOWN * .62, g.p(10, 0) + DOWN * .62, "t", DOWN, color=SKY, size=34)
        hdim = dim(g.p(10, 0) + LEFT * .22, g.p(10, f(10)) + LEFT * .22, r"19 - \tfrac{t^2}{19}", LEFT, color=INK, size=34)
        self.assert_layout_safe(VGroup(tdim, hdim), "vung2", "kichthuoc")
        b1 = row(T("Gọi"), M_("t", SKY), T("là nửa chiều rộng màn hình,"), M_("0 < t < 19."))
        b2 = row(M_("C"), T("thuộc"), M_("(P)"), T("nên"), M_(r"BC = 19 - \dfrac{t^2}{19}."))
        b3 = row(T("Diện tích màn hình:"))
        b4 = row(M_(r"S_1 = 2t\left(19 - \dfrac{t^2}{19}\right) = 38t - \dfrac{2t^3}{19}.", SKY))
        g32 = layout_left_column([b1, b2, b3, b4], top_y=-1.25, buff=.34)
        self.assert_layout_safe(g32, "vung3", "b2")
        upd_names(names)
        self.say("s3_5", FadeOut(g31, shift=UP * .08), FadeOut(VGroup(top, foot)), new_step("Bước 2 · Diện tích từng phần"),
                 op[0].animate.set_value(.66), op[1].animate.set_value(.14), op[2].animate.set_value(.14),
                 smooth_reveal(names), Create(tdim), smooth_write(b1), max_anim=1.9)
        self.say("s3_6", Create(hdim), smooth_write(b2), max_anim=1.7)
        self.say("s3_7", LaggedStart(smooth_write(b3), smooth_write(b4), lag_ratio=.5), max_anim=2.2)
        self.mark_qa("hoi3_buoc2a")

        c1 = row(T("Phần vòm giữa"), M_("(P)"), T("và đường thẳng"), M_(r"CD{:}"))
        c2 = MathTex(r"S_3", r"=", r"\int_{-t}^{t}\left[\left(19 - \frac{x^2}{19}\right) - \left(19 - \frac{t^2}{19}\right)\right]dx", font_size=35, color=INK)
        c3 = MathTex(r"{}", r"=", r"\int_{-t}^{t}\frac{t^2 - x^2}{19}\,dx = ", r"\frac{4t^3}{57}.", font_size=35, color=INK)
        c3[3].set_color(RED)
        c5 = row(T("Cả cổng:"), M_(r"S = \displaystyle\int_{-19}^{19}\left(19 - \frac{x^2}{19}\right)dx = \frac{1444}{3}."))
        g33 = layout_left_column([c1, c2, c3, c5], top_y=-1.2, buff=.24)
        c3.shift(RIGHT * (c2[1].get_center()[0] - c3[1].get_center()[0]))
        self.assert_layout_safe(g33, "vung3", "b2b")
        self.say("s3_8", FadeOut(g32, shift=UP * .08), FadeOut(tdim), FadeOut(hdim),
                 op[0].animate.set_value(.14), op[2].animate.set_value(.78),
                 LaggedStart(smooth_write(c1), smooth_write(c2), lag_ratio=.5), max_anim=2.6)
        self.say("s3_9", smooth_write(c3), max_anim=1.9)
        self.say("s3_10", op[0].animate.set_value(.5), op[1].animate.set_value(.5), op[2].animate.set_value(.5), smooth_write(c5), max_anim=1.9)
        self.mark_qa("hoi3_buoc2b")

        # ================= BƯỚC 3: HÀM CHI PHÍ =================
        flat6 = label_group(("6", "6", "6"))
        diff = label_group((r"6 - 4", "6", r"6 + 4"))
        e1 = row(T("Lấy giá"), M_("6", GOLD), T("làm chuẩn cho cả cổng."))
        e2 = row(T("Màn hình bớt"), M_("4,"), T("phần vòm cộng"), M_("4{:}"))
        e3 = row(M_(r"T = 6S - 4S_1 + 4S_3.", GOLD), size=33)
        g34 = layout_left_column([e1, e2, e3], top_y=-1.35, buff=.44)
        self.assert_layout_safe(g34, "vung3", "b3a")
        self.say("s3_11", FadeOut(g33, shift=UP * .08), new_step("Bước 3 · Hàm chi phí"), FadeOut(axl), FadeOut(ax),
                 *[o.animate.set_value(.42) for o in op], smooth_reveal(flat6), smooth_write(e1), max_anim=1.9)
        self.say("s3_12", op[0].animate.set_value(.62), op[2].animate.set_value(.62), FadeOut(flat6), FadeIn(diff),
                 LaggedStart(smooth_write(e2), smooth_write(e3), lag_ratio=.8), max_anim=3.0)
        self.mark_qa("hoi3_buoc3a")
        h1 = MathTex("T", "=", r"6 \cdot \frac{1444}{3} - 4\left(38t - \frac{2t^3}{19}\right) + 4 \cdot \frac{4t^3}{57}", font_size=36, color=INK)
        h2 = MathTex("{}", "=", r"2888 - 152t + \frac{8t^3}{19} + \frac{16t^3}{57}", font_size=36, color=INK)
        h3 = row(T("Vậy"), M_(r"T(t) = 2888 - 152t + \dfrac{40t^3}{57}.", GOLD), size=29)
        g35 = layout_left_column([h1, h2, h3], top_y=-1.35, buff=.42)
        h2.shift(RIGHT * (h1[1].get_center()[0] - h2[1].get_center()[0]))
        self.assert_layout_safe(g35, "vung3", "b3b")
        self.say("s3_13", FadeOut(g34, shift=UP * .08), smooth_write(h1), max_anim=2.2)
        self.say("s3_14", LaggedStart(smooth_write(h2), smooth_write(h3), lag_ratio=.8), max_anim=3.2)
        self.mark_qa("hoi3_buoc3b")

        # ================= BƯỚC 4: CỰC TRỊ =================
        # cổng thu lên trên, đồ thị T(t) ở dưới, cùng chạy theo t
        gx0, gy0, sx, sy = -2.7, .12, 5.4 / 17, 2.25 / 1500
        gp = lambda tt, c: np.array([gx0 + tt * sx, gy0 + (c - 1750) * sy, 0])
        gaxes = VGroup(Arrow([gx0 - .2, gy0, 0], [gx0 + 5.85, gy0, 0], buff=0, stroke_width=2.2, color=TEXT_SUB, tip_length=.15, max_tip_length_to_length_ratio=.2),
                       Arrow([gx0, gy0 - .15, 0], [gx0, gy0 + 2.5, 0], buff=0, stroke_width=2.2, color=TEXT_SUB, tip_length=.15, max_tip_length_to_length_ratio=.2),
                       MathTex("t", font_size=30, color=TEXT_SUB).move_to([gx0 + 6.05, gy0, 0]),
                       MathTex("T(t)", font_size=30, color=TEXT_SUB).move_to([gx0 - .48, gy0 + 2.3, 0]))
        tt = np.linspace(0, 16, 240)
        gcurve = VMobject(stroke_color=GOLD, stroke_width=4.2).set_points_as_corners([gp(v, cost(v)) for v in tt])
        gdot = always_redraw(lambda: VGroup(
            DashedLine(gp(t.get_value(), cost(t.get_value())), [gp(t.get_value(), 0)[0], gy0, 0], color=TEXT_SUB, stroke_width=1.6, dash_length=.08),
            Dot(gp(t.get_value(), cost(t.get_value())), radius=.09, color=RED)))
        tmin = MathTex(r"\tfrac{19}{\sqrt5}", font_size=32, color=INK).next_to([gp(T0, 0)[0], gy0, 0], DOWN, buff=.1)
        self.assert_layout_safe(VGroup(gaxes, gcurve, gdot, tmin), "vung2", "dothi")
        k1 = row(M_(r"T'(t) = -152 + \dfrac{40t^2}{19}"))
        k2 = row(M_(r"T'(t) = 0 \Leftrightarrow t^2 = \dfrac{152 \cdot 19}{40} = \dfrac{361}{5}"))
        k3 = row(M_(r"\Leftrightarrow\ t = \dfrac{19}{\sqrt5} \approx 8{,}5\ \mathrm{m}.", GOLD))
        k4 = row(T("Qua điểm này"), M_("T'"), T("đổi dấu từ âm sang dương,"))
        k5 = row(T("nên"), M_("T"), T("đạt giá trị nhỏ nhất tại đây."))
        g41 = layout_left_column([k1, k2, k3, k4, k5], top_y=-1.2, buff=.25)
        self.assert_layout_safe(g41, "vung3", "b4")
        small = Gate(.1135, 0, 3.15)
        s0, o0 = g.s, g.o.copy()

        def shrink(_, a):
            g.s = s0 + (small.s - s0) * a
            g.o = o0 + (small.o - o0) * a
        self.say("s4_1", FadeOut(g35, shift=UP * .08), FadeOut(diff), FadeOut(names), new_step("Bước 4 · Giá trị nhỏ nhất"),
                 UpdateFromAlphaFunc(VMobject(), shrink), LaggedStart(Create(gaxes), Create(gcurve), FadeIn(gdot), lag_ratio=.4),
                 smooth_write(k1), max_anim=2.6)
        self.say("s4_2", t.animate.set_value(T0), LaggedStart(smooth_write(k2), smooth_write(k3), smooth_reveal(tmin), lag_ratio=.7), max_anim=3.4)
        self.say("s4_3", go_through(t, [T0, 3.5, 14.5, T0], 3.3),
                 LaggedStart(smooth_write(k4), smooth_write(k5), lag_ratio=.8), max_anim=3.4)
        self.mark_qa("hoi4_buoc4")

        # ================= BƯỚC 5: THAY SỐ =================
        l1 = row(T("Tại"), M_(r"t = \dfrac{19}{\sqrt5}{:}"), M_(r"\dfrac{40t^2}{19} = 152\ \Rightarrow\ \dfrac{40t^3}{57} = \dfrac{152t}{3}."))
        l2 = MathTex(r"T_{\min}", "=", r"2888 - 152t + \frac{152t}{3}", "=", r"2888 - \frac{2}{3} \cdot 152t", font_size=35, color=INK)
        l3 = MathTex("{}", "=", r"2888 - \frac{2}{3} \cdot \frac{152 \cdot 19}{\sqrt5}", font_size=35, color=INK)
        l4 = MathTex("{}", "=", r"2888 - \frac{5776}{3\sqrt5}.", font_size=35, color=GOLD)
        g42 = layout_left_column([l1, l2, l3, l4], top_y=-1.2, buff=.32)
        for m in (l3, l4):
            m.shift(RIGHT * (l2[1].get_center()[0] - m[1].get_center()[0]))
        self.assert_layout_safe(g42, "vung3", "b5")
        self.say("s4_4", FadeOut(g41, shift=UP * .08), new_step("Bước 5 · Thay số"), smooth_write(l1), max_anim=2.4)
        self.say("s4_5", smooth_write(l2), max_anim=2.2)
        self.say("s4_6", LaggedStart(smooth_write(l3), smooth_write(l4), lag_ratio=.9), max_anim=3.2)
        self.mark_qa("hoi4_buoc5")

        # ================= HỒI 5: KHUNG TƯ DUY =================
        n1 = make_paragraph([T("Nhiều vùng giá khác nhau: chọn một ẩn rồi viết mọi diện tích theo ẩn đó.")], text_size=28, pitch=.52)
        n2 = make_paragraph([T("Các mức giá cách đều: lấy giá ở giữa làm chuẩn, rẻ hơn thì bớt, đắt hơn thì cộng.")], text_size=28, pitch=.52)
        n3 = make_paragraph([T("Màn hình lớn nhất chưa chắc rẻ nhất, hãy để đạo hàm trả lời.")], text_size=28, pitch=.52)
        y = -1.3
        for n in (n1, n2, n3):
            n.shift(UP * (y - n.get_top()[1]))
            y = n.get_bottom()[1] - .4
        g5 = VGroup(n1, n2, n3)
        self.assert_layout_safe(g5, "vung3", "h5")
        self.say("s5_1", FadeOut(g42, shift=UP * .08), new_step("Nhìn lại cách nghĩ"), smooth_write(n1, lag_ratio=.04), max_anim=2.0)
        self.say("s5_2", smooth_write(n2, lag_ratio=.04), max_anim=2.0)
        self.say("s5_3", smooth_write(n3, lag_ratio=.04), max_anim=2.0)
        self.mark_qa("hoi5_tong_ket")

        # ================= HỒI 6: CAO TRÀO =================
        gate.clear_updaters()
        gdot.clear_updaters()
        cap = make_inline_row([T("Chi phí nhỏ nhất", TEXT_SUB)], text_size=36).move_to([0, 3.1, 0])
        form = MathTex(r"T_{\min} = 2888 - \frac{5776}{3\sqrt5}", font_size=46, color=INK).move_to([0, 2.05, 0])
        num = MathTex(r"2026{,}96", font_size=150, color=GOLD).move_to([0, .35, 0])
        unit = make_inline_row([T("triệu đồng", TEXT_SUB)], text_size=36).move_to([0, -1.05, 0])
        approx = MathTex(r"\approx\ ?", font_size=90, color=INK).move_to([0, -2.3, 0])
        self.assert_layout_safe(VGroup(cap, form, num, unit, approx), "vung2_3", "h6")
        now = self.now
        self.fx.key("amb", now, .5)
        self.fx.key("laser", now, .25)
        self.say("s6_1", FadeOut(g5, shift=UP * .08), FadeOut(VGroup(gate, gaxes, gcurve, gdot, tmin)), new_step("Chốt đáp án"),
                 LaggedStart(smooth_reveal(cap), smooth_write(form), FadeIn(num, scale=.8), smooth_reveal(unit), lag_ratio=.5), max_anim=2.8)
        self.say("s6_2", smooth_reveal(approx), max_anim=.6)
        # ba giây cuối cùng của năm 2026: lặng đi, chỉ còn tiếng tích tắc
        self.fx.freeze_from = self.now
        self.fx.key("amb", self.now, 0, .3)
        self.fx.key("laser", self.now, 0, .3)
        self.fx.key("bloom", self.now + .3, .35, 2.4)
        t0 = self.now + COUNT_HOLD
        show = [(0, 0, 4.9, 2.3, 0), (.12, -2.6, 2.9, 1.8, 1), (.22, 2.6, 3.1, 1.8, 2), (.7, -2.2, 5.9, 1.7, 3), (.95, 2.4, 6.0, 1.8, 0),
                (1.4, 0, 6.4, 1.6, 1), (1.8, -3.2, 4.4, 1.6, 2), (2.1, 3.1, 4.2, 1.7, 1),
                (.45, -2.3, -2.3, 1.7, 0), (.75, 2.4, -2.9, 1.8, 1), (1.25, 0, -3.3, 1.7, 2), (1.9, -2.7, -3.4, 1.5, 3)]
        for d, x, yy, r, c in show:
            self.fx.burst(t0 + d, x, yy, r, 1.25, c, n=170)
        rng = np.random.default_rng(1)
        d = 2.7
        while d < 32:
            self.fx.burst(t0 + d, rng.uniform(-3.4, 3.4), rng.uniform(4.3, 6.6), rng.uniform(1.2, 2.0), 1.05, int(rng.integers(5)), n=130)
            d += rng.uniform(.35, .75)
        for i in range(3):
            self.sfx(f"tick{i}", self.snd_tick(1250 if i < 2 else 1560))
            if i == 0:
                self.play(FadeOut(VGroup(title, step, cap, form, unit, approx)), num.animate.scale(1.04), run_time=.5)
                self.wait(.5)
            else:
                self.play(num.animate.scale(1.04), run_time=.4)
                self.wait(.6)
        self.mark_qa("hoi6_lang")

        self.fx.revealed = self.now
        self.fx.key("bloom", self.now, 1.0, .25)
        self.fx.key("laser", self.now, 3.2, .3)
        big = Text("2027", font=SERIF_FONT, weight=BOLD, font_size=200).set_color_by_gradient("#FFF3C4", "#FFD04A", "#FF9F1C")
        big.scale_to_fit_width(6.9).move_to([0, .9, 0])
        big.set_stroke("#FFF6D8", width=1.6, opacity=.9)
        self.assert_layout_safe(big, "vung2_3", "2027")
        self.sfx("phao_hoa", self.snd_fireworks(8.0, 10), gain=-7)
        self.say("s6_3", Succession(FadeOut(num, scale=1.25, run_time=.14),
                                    FadeIn(big, scale=.25, rate_func=rate_functions.ease_out_back, run_time=.76)), max_anim=.9)
        self.mark_qa("hoi6_2027")
        ans = make_box(make_inline_row([T("Đáp số:", ANS_BORDER), M_(r"2026{,}96 \approx \boldsymbol{2027}"), T("triệu đồng.")], text_size=32),
                       fill_color=ANS_BG, border_color=ANS_BORDER)
        ans.move_to([0, .55, 0])
        wish = VGroup(*[make_inline_row([T(x)], text_size=31) for x in
                        ("Chúc các bạn một năm mới 2027", "thật bùng nổ, học giỏi,", "thi đỗ nguyện vọng 1!")])
        for k, w in enumerate(wish):
            w.shift([-w.get_center()[0], -.95 - .55 * k - w.baseline_y, 0])
        bye = make_inline_row([T("Hẹn gặp lại trên kênh", TEXT_SUB)], text_size=30).move_to([0, -2.85, 0])
        ch = Text(KENH, font=SERIF_FONT, weight=BOLD, font_size=96).set_color_by_gradient("#FFF3C4", "#FFD04A", "#FFB020")
        if ch.width > 6.6:
            ch.scale_to_fit_width(6.6)
        ch.move_to([0, -3.85, 0])
        line = Line(LEFT * 1.6, RIGHT * 1.6, color=RED, stroke_width=3).move_to([0, -4.75, 0])
        self.assert_layout_safe(VGroup(ans, wish, bye, ch, line), "vung2_3", "ket")
        self.fx.key("bloom", self.now, .55, .8)
        self.say("s6_4", big.animate.scale(.78).move_to([0, 2.85, 0]),
                 LaggedStart(FadeIn(ans, shift=UP * .1), *[smooth_write(w) for w in wish], smooth_reveal(bye),
                             FadeIn(ch, scale=.85), Create(line), lag_ratio=.55), max_anim=5.0)
        self.wait(2.2)
        self.mark_qa("hoi6_ket")
