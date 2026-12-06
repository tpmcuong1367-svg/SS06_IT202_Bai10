"""Hàng chờ đơn của bếp trung tâm: hàng đợi vòng (circular queue) trên vùng lưu trữ cố định."""


class KitchenQueue:
    def __init__(self, capacity):
        if isinstance(capacity, bool) or not isinstance(capacity, int) or capacity <= 0:
            raise ValueError("Sức chứa phải là số nguyên dương")
        self._capacity = capacity
        self._data = [None] * capacity  # Có sẵn: vùng lưu trữ cố định
        self._head = 0   # ô của đơn đứng đầu hàng
        self._size = 0   # số đơn đang chờ

    def enqueue(self, code):
        if self.is_full():
            return False
        # Ô ghi đơn mới = (head + size) % capacity -> O(1), tự quay về ô 0
        tail = (self._head + self._size) % self._capacity
        self._data[tail] = code
        self._size += 1
        return True

    def dequeue(self):
        if self._size == 0:
            return None
        code = self._data[self._head]
        self._data[self._head] = None  # không giữ tham chiếu thừa
        self._head = (self._head + 1) % self._capacity  # không dồn phần tử
        self._size -= 1
        return code

    def peek(self):
        return None if self._size == 0 else self._data[self._head]

    def size(self):
        return self._size

    def is_full(self):
        return self._size == self._capacity

    def to_list(self):
        # O(n): đọc từ head, quay vòng bằng %
        return [self._data[(self._head + i) % self._capacity] for i in range(self._size)]


if __name__ == "__main__":
    q = KitchenQueue(3)
    print("Thêm 4 đơn:", [q.enqueue(f"GF{i}") for i in range(1, 5)])
    print(f"Nấu: {q.dequeue()} | đầu hàng: {q.peek()} | hàng: {q.to_list()}")
    print(f"Thêm GF5: {q.enqueue('GF5')} | hàng: {q.to_list()} | đầy: {q.is_full()}")
    print("Nấu hết:", [q.dequeue() for _ in range(4)], "| còn:", q.size())

    q = KitchenQueue(50)
    cooked = 0
    for i in range(200000):
        q.enqueue(f"GF{i}")
        if q.size() > 40:
            q.dequeue()
            cooked += 1
    print(f"200.000 đơn, đã nấu: {cooked} | đang chờ: {q.size()} | đầu hàng: {q.peek()}")
