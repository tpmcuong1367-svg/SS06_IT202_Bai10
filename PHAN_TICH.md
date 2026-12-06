# PHAN_TICH.md — Bài 10: Hàng chờ vòng cho bếp trung tâm

## 1. Phân tích Input/Output

| Hàm | Input | Output thường | Bẫy |
|---|---|---|---|
| `KitchenQueue(capacity)` | `int` > 0 | đối tượng, `_data = [None]*capacity` | 0, âm, float, str, None, bool → `ValueError("Sức chứa phải là số nguyên dương")` |
| `enqueue(code)` | mã đơn (`str`) | `True` | hàng đầy → `False`, hàng giữ nguyên (bẫy 1) |
| `dequeue()` | không | mã đơn đầu hàng | rỗng → `None` (bẫy 1); ô vừa lấy được gán `None` (bẫy 4) |
| `peek()` | không | mã đơn đầu, không xóa | rỗng → `None` |
| `size()` | không | `int` 0..capacity | — |
| `is_full()` | không | `bool` | capacity 1: đầy ngay sau 1 đơn (bẫy 3) |
| `to_list()` | không | `list` từ đầu tới cuối hàng | rỗng → `[]`; đơn nằm vắt qua cuối/đầu vùng vẫn đúng thứ tự (bẫy 2) |

## 2. Thiết kế giải pháp

Lưu thêm hai số: `head` (ô của đơn đầu hàng) và `size` (số đơn đang chờ). Ô cuối hàng không cần lưu, tính được từ hai số này.

**Công thức** (`cap` = capacity):
- Ô ghi đơn mới: `tail = (head + size) % cap`
- Sau khi lấy: `head = (head + 1) % cap`, `size -= 1`

**Quay về đầu vùng:** khi `head + size` hoặc `head + 1` đạt `cap` (vượt ô cuối), phép `% cap` cho kết quả 0, tức là quay về ô 0. Vùng nhớ coi như một vòng tròn.

**Bẫy 2** (cap = 3, ô viết `[ô0, ô1, ô2]`):

| Bước | Vùng lưu trữ | head | size |
|---|---|---|---|
| Thêm a, b, c | `[a, b, c]` | 0 | 3 |
| Lấy 2 đơn (a, b) | `[None, None, c]` | 2 | 1 |
| Thêm d: tail = (2+1)%3 = 0 | `[d, None, c]` | 2 | 2 |
| Thêm e: tail = (2+2)%3 = 1 | `[d, e, c]` | 2 | 3 |

Thứ tự đọc từ head: ô2, ô0, ô1 → `c, d, e`.

**So với `list` + `pop(0)`:** mỗi lần `pop(0)` từ hàng đầy 50 đơn phải dịch 49 tham chiếu. Lấy 200.000 đơn: ≈ 200.000 × 49 ≈ **9,8 triệu** lần dịch (khi hàng luôn gần đầy). Bản vòng: **0** lần dịch, chỉ cập nhật `head` và `size`.

**Nếu cho hàng tự mở rộng khi đầy:** tạo vùng mới `new_cap` lớn hơn, rồi chép **theo thứ tự logic**, không chép nguyên vùng cũ:
`new_data[i] = old_data[(head + i) % old_cap]` với `i = 0..size-1`.
Sau đó đặt `head = 0`, `cap = new_cap`. Nếu chép nguyên vùng cũ giữ `head` cũ, các đơn nằm vắt qua cuối vùng sẽ bị sai thứ tự, hoặc `tail` rơi vào chỗ trống ở giữa hàng. Chi phí chép O(n), nhưng nếu nhân đôi capacity thì chi phí chia đều (amortized) mỗi `enqueue` vẫn O(1).

## 3. Bộ dữ liệu thử

| # | Bẫy | Đầu vào | Mong đợi (tính tay) | Kết quả chạy thật |
|---|---|---|---|---|
| 1 | 1 | cap 2: enqueue a, b, c | `[True, True, False]`, hàng `[a, b]` | `[True, True, False]` |
| 2 | 1 | cap 2: dequeue khi rỗng | `None` | `None` |
| 3 | 2 | cap 3: thêm a, b, c; lấy 2; thêm d, e | `to_list = [c, d, e]`, `_data = [d, e, c]` | `['c','d','e']`, `['d','e','c']` |
| 4 | 3 | cap 1: (enqueue, dequeue) × x, y, z | `[True, x, True, y, True, z]` | giống mong đợi |
| 5 | 4 | cap 3: thêm 3, lấy 3 | `_data = [None]*3` | `[None, None, None]` |
| 6 | 5 | cap 50: 200.000 lượt thêm + lấy | < 1 giây, không dùng pop/insert/append/remove/del | ≈ 0,06 giây |
| 7 | — | `KitchenQueue(0)`, `(-1)`, `(2.5)`, `("3")` | `ValueError("Sức chứa phải là số nguyên dương")` | đúng thông báo |
| 8 | — | Kịch bản chạy thử trong đề | 5 dòng in ra như đề | khớp đủ 5 dòng |

## 4. Độ phức tạp

| Thao tác | Thời gian |
|---|---|
| `__init__` | O(capacity) (tạo vùng một lần) |
| `enqueue` | O(1) |
| `dequeue` | O(1) |
| `peek` | O(1) |
| `size` | O(1) |
| `is_full` | O(1) |
| `to_list` | O(n), n = số đơn đang chờ |

Bộ nhớ phụ: **O(capacity)** cho vùng lưu trữ, cộng thêm O(1) cho `head`, `size`. Không cấp thêm bộ nhớ trong suốt quá trình chạy. Hàm `to_list` tạo một list kết quả O(n), nhưng đó là dữ liệu trả về, không nằm trong vùng lưu trữ.
