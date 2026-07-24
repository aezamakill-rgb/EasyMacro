"""Event Bus กลาง — pub/sub ภายในโปรเซส (thread-safe)

ออกแบบให้ย้ายไป message queue ภายนอก (Redis/MQTT) ได้ภายหลังโดยคง API เดิม:
subscribe(*patterns) -> Subscription (มีคิวของตัวเอง), publish(topic, data, source)

นโยบายคิวเต็ม: ทิ้งของเก่าสุดแล้วเก็บของใหม่ (ข้อมูลสดสำคัญกว่า) + นับจำนวนที่ทิ้งไว้ดู
"""
import itertools
import queue
import threading
import time


class Event:
    __slots__ = ("seq", "ts", "topic", "source", "data")

    def __init__(self, seq, ts, topic, source, data):
        self.seq = seq
        self.ts = ts
        self.topic = topic
        self.source = source
        self.data = data

    def __repr__(self):
        return f"<Event #{self.seq} {self.topic} from {self.source}>"


def topic_matches(pattern, topic):
    """เทียบ topic กับ pattern:  "a.b" ตรงตัว | "a.*" ทุกอย่างใต้ a. | "*" ทุก topic"""
    if pattern == "*" or pattern == topic:
        return True
    if pattern.endswith(".*") and topic.startswith(pattern[:-1]):
        return True
    return False


class Subscription:
    def __init__(self, patterns, maxsize):
        self.patterns = tuple(patterns) or ("*",)
        self.queue = queue.Queue(maxsize)
        self.dropped = 0

    def matches(self, topic):
        return any(topic_matches(p, topic) for p in self.patterns)

    def get(self, timeout=None):
        """ดึง event ถัดไป — timeout None/0 = ไม่รอ, >0 = รอไม่เกินนั้น  คืน None ถ้าไม่มี"""
        try:
            if timeout is None or timeout <= 0:
                return self.queue.get_nowait()
            return self.queue.get(timeout=timeout)
        except queue.Empty:
            return None


class EventBus:
    def __init__(self):
        self._subs = []
        self._lock = threading.Lock()
        self._seq = itertools.count(1)
        self.published = 0

    def subscribe(self, *patterns, maxsize=800):
        sub = Subscription(patterns, maxsize)
        with self._lock:
            self._subs.append(sub)
        return sub

    def unsubscribe(self, sub):
        with self._lock:
            if sub in self._subs:
                self._subs.remove(sub)

    def publish(self, topic, data=None, source="?"):
        ev = Event(next(self._seq), time.time(), topic, source, data or {})
        with self._lock:
            subs = list(self._subs)
            self.published += 1
        for s in subs:
            if not s.matches(topic):
                continue
            try:
                s.queue.put_nowait(ev)
            except queue.Full:
                try:
                    s.queue.get_nowait()
                    s.dropped += 1
                except queue.Empty:
                    pass
                try:
                    s.queue.put_nowait(ev)
                except queue.Full:
                    s.dropped += 1
        return ev

    def stats(self):
        with self._lock:
            return {"subs": len(self._subs), "published": self.published,
                    "dropped": sum(s.dropped for s in self._subs)}
