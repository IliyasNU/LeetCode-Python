# Python cheat sheet for interview

Python equivalents of everything in the original *Java cheat sheet* and *C++ cheat sheet*.

## Basics

```python
x = a if condition else b              # ternary conditional operator
float("inf"), float("-inf")            # stand-ins for Integer.MAX_VALUE / INT_MIN
import sys; sys.maxsize                # largest "machine" int (Python ints are unbounded)
a // b, a % b, divmod(a, b)            # integer division rounds toward -inf (Java/C++ round toward 0!)
int(a / b)                             # Java-style truncating division
```

**Import problem:** Python can't find a module in the same folder (inside a package) → use a relative import:
`from .module_name import function_name`

## Conversions

```python
int("1024")                 # str -> int        (Integer.parseInt / stoi)
str(1024)                   # int -> str        (String.valueOf / to_string)
"".join(char_list)          # list of chars -> str  (new String(chArray))
list(s)                     # str -> list of chars  (s.toCharArray())
ord("a"), chr(97)           # char <-> code point
list(t), tuple(l)           # list <-> tuple
int("ff", 16), bin(5), hex(255)
```

## String (immutable)

```python
s = "a*b*c"
s[i]; len(s)
s[0:1]; s[1:]               # substring [0, 1), [1, len)
s == "b"; s < "b*c*d"       # equality / lexicographic comparison
s.strip(); s.lstrip(); s.rstrip()
s.find("a")                 # first index, -1 if absent (s.index raises ValueError)
s.find("a", 2)              # search from index 2
s.rfind("a")                # lastIndexOf
s.replace(old, new)         # replaceAll (literal); use re.sub for regex
s.split("*")                # no escaping needed - the delimiter is literal
s.split()                   # split on any whitespace run, drops empty parts
",".join(words)             # String.join
s[::-1]                     # reversed string
s.startswith("a"); s.endswith("c")
s.isdigit(); s.isalpha(); s.isalnum(); s.lower(); s.upper()
f"{name}: {value:.2f}"      # formatting
```

**StringBuilder / stringstream** → collect pieces in a list and join once:

```python
parts = []
parts.append("a")
parts.insert(0, "a")
del parts[i]
parts.reverse()
res = "".join(parts)
```

## List (ArrayList / vector / array)

```python
arr = [0] * 10                              # new int[10]
grid = [[0] * cols for _ in range(rows)]    # 2-D: never [[0] * cols] * rows (shared rows!)
arr.append(14); arr.insert(0, 10)
arr[i]; arr[i] = v
arr.pop()                    # remove last;  arr.pop(i) removes index i
arr.remove(x)                # remove first occurrence of value x
arr.index(x)                 # first index (ValueError if absent)
arr[from_:to]                # subList [from, to)
arr.sort()                   # in place, ascending;  sorted(arr) returns a new list
arr.sort(reverse=True)
arr.sort(key=lambda p: (p[0], -p[1]))       # custom comparator via key
from functools import cmp_to_key
arr.sort(key=cmp_to_key(lambda a, b: a - b))  # Java-style compare(o1, o2)
arr.reverse(); arr[::-1]
arr[i], arr[j] = arr[j], arr[i]             # Collections.swap
x in arr                                   # contains, O(n)
min(arr), max(arr), sum(arr)
[None] * n                                 # Collections.nCopies
for i, v in enumerate(arr): ...
for a, b in zip(xs, ys): ...
```

Binary search (`lower_bound` / `upper_bound`):

```python
from bisect import bisect_left, bisect_right, insort
bisect_left(arr, x)    # first index with arr[i] >= x
bisect_right(arr, x)   # first index with arr[i] >  x
insort(arr, x)         # insert keeping arr sorted, O(n)
```

## dict (HashMap / unordered_map), set (HashSet)

```python
m = {}
m["c"] = 1
m["c"]                        # KeyError if absent
m.get(key, default)           # getOrDefault
m.pop("c", None)              # remove
key in m                      # containsKey
value in m.values()           # containsValue (O(n))
for k in m: ...               # keySet
for v in m.values(): ...
for k, v in m.items(): ...    # entrySet
len(m); not m                 # size / isEmpty
m.setdefault(key, []).append(val)       # computeIfAbsent(...).add(val)

from collections import defaultdict, Counter
g = defaultdict(list); g[key].append(val)   # RECOMMENDED !!!
cnt = Counter("aabbbc")                       # {'b': 3, 'a': 2, 'c': 1}
cnt.most_common(2)

s = set()
s.add(10); s.discard(10); s.remove(10)   # remove raises KeyError if absent
10 in s
a & b         # retainAll  (intersection)
a - b         # removeAll  (difference)
a | b         # addAll     (union)
a >= b        # containsAll
frozenset(a)  # unmodifiable set
```

**dict keeps insertion order** (Python 3.7+), so it already behaves like
`LinkedHashMap`; `collections.OrderedDict` adds `move_to_end` / `popitem(last=False)` (handy for an LRU cache).

### Sorted map / set (TreeMap, TreeSet, std::map, std::set)

There is no built-in balanced BST. Options:

```python
# 1) sortedcontainers (available on LeetCode): pip install sortedcontainers
from sortedcontainers import SortedList, SortedDict, SortedSet
sl = SortedList([3, 1, 2])
sl.add(5); sl.remove(1)
sl[0], sl[-1]                         # first() / last()
i = sl.bisect_left(k)
sl[i] if i < len(sl) else None        # ceiling(k)   smallest >= k
i = sl.bisect_right(k)
sl[i] if i < len(sl) else None        # higher(k)    smallest >  k
i = sl.bisect_right(k) - 1
sl[i] if i >= 0 else None             # floor(k)     greatest <= k
i = sl.bisect_left(k) - 1
sl[i] if i >= 0 else None             # lower(k)     greatest <  k
sd = SortedDict(); sd.peekitem(0)     # firstEntry
sd.irange(maximum=k, inclusive=(True, False))   # headMap(k)

# 2) Plain sorted list + bisect when there are few insertions.
# 3) Iterate a dict in key order: for k in sorted(m): ...
```

## Stack, Queue, Deque, PriorityQueue

```python
stack = []
stack.append(10); stack.pop(); stack[-1]; not stack; len(stack)

from collections import deque
q = deque()
q.append(10); q.popleft(); q[0]        # offer / poll / peek
dq = deque()                           # monotone queue
dq.appendleft(x); dq.append(x)
dq[0]; dq[-1]
dq.popleft(); dq.pop()

import heapq                           # min-heap on a plain list
pq = []
heapq.heappush(pq, 10)
heapq.heappop(pq); pq[0]
heapq.heapify(arr)                     # O(n)
heapq.heappush(pq, -x)                 # max-heap: push negatives
heapq.heappush(pq, (priority, idx, item))   # tuples compare element-wise
heapq.nsmallest(k, arr); heapq.nlargest(k, arr)
```

Custom ordering (`Comparable`):

```python
from dataclasses import dataclass, field

@dataclass(order=True)
class Node:
    x: int                              # compared first -> min-heap by x
    y: int = field(compare=False)

# or define __lt__:
class Node:
    def __init__(self, x, y): self.x, self.y = x, y
    def __lt__(self, other): return self.x < other.x   # other.x < self.x for max-heap
```

## Enum

```python
from enum import Enum, Flag, auto

class Gfg(Flag):
    CODE = auto(); LEARN = auto(); CONTRIBUTE = auto(); QUIZ = auto()

set1 = Gfg.QUIZ | Gfg.CONTRIBUTE | Gfg.LEARN | Gfg.CODE   # EnumSet.of
set2 = ~set1                                              # complementOf
list(Gfg)                                                 # allOf
```

## Random / Math

```python
import random, math
random.randrange(100)      # int in [0, 100)
random.randint(a, b)       # int in [a, b]
random.random()            # float in [0, 1)
random.choice(arr); random.shuffle(arr); random.sample(arr, k)

x ** y; pow(x, y, mod)     # Math.pow; modular power
round(a); abs(v); math.sqrt(v); math.isqrt(n)
math.sin(rad); math.pi; math.e
math.gcd(a, b); math.lcm(a, b); math.comb(n, k); math.factorial(n)
math.floor(x); math.ceil(x)
```

## Functions / lambdas

```python
f = lambda a: a.can_hop()          # a -> a.canHop()
from typing import Callable, Protocol
class Sprint(Protocol):            # "functional interface"
    def __call__(self, animal) -> None: ...
from functools import lru_cache, cache, reduce, partial
@lru_cache(maxsize=None)           # memoization for DFS / DP
def dp(i, j): ...
```

## Input / output, files, URL

```python
import sys
n = int(input())
for line in sys.stdin:             # while (in.hasNext())
    line = line.rstrip("\n")
data = sys.stdin.read().split()    # fast bulk input

with open("in.txt") as f:          # closed automatically
    for line in f: ...
with open("out.txt", "w") as out:
    for k, v in m.items():
        out.write(f"{k} {v}\n")

from urllib.request import urlopen
with urlopen("http://foo.com/wordlist.txt") as resp:
    res = resp.read().decode().splitlines()
```

## Concurrency (Java Atomic / ExecutorService / synchronized / concurrent collections)

See also [Python_Concurrency.md](Python_Concurrency.md).

```python
import threading
lock = threading.Lock()            # synchronized block
with lock:
    counter += 1                   # no AtomicInteger: guard read-modify-write with a lock
rlock = threading.RLock()          # reentrant lock (like synchronized / ReentrantLock)

from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor, as_completed
with ThreadPoolExecutor(max_workers=4) as service:    # newFixedThreadPool(4)
    future = service.submit(task, arg)                # submit(Callable)
    future.done(); future.cancel(); future.cancelled()
    future.result(); future.result(timeout=5)         # get() / get(timeout)
    for f in as_completed(futures): ...
# leaving the with-block == shutdown(wait=True); service.shutdown(cancel_futures=True) ~ shutdownNow

threading.Timer(delay, fn).start()                    # schedule(..., delay)

import queue
bq = queue.Queue()                 # LinkedBlockingQueue (thread-safe)
bq.put(x, timeout=1); bq.get(timeout=1)               # raise queue.Full / queue.Empty on timeout
queue.PriorityQueue(); queue.LifoQueue()
# collections.deque append/popleft are thread-safe  -> ConcurrentLinkedQueue/Deque

barrier = threading.Barrier(n)     # CyclicBarrier
event = threading.Event()          # CountDownLatch(1): event.set() / event.wait()
sem = threading.Semaphore(3)
```

A `CountDownLatch(n)` in Python:

```python
class CountDownLatch:
    def __init__(self, count):
        self.count = count
        self.cond = threading.Condition()
    def count_down(self):
        with self.cond:
            self.count -= 1
            if self.count <= 0:
                self.cond.notify_all()
    def wait(self):
        with self.cond:
            self.cond.wait_for(lambda: self.count <= 0)
```

## OOP review

```python
class Foo:
    num = 97                       # class attribute (Java static field), set when the class body runs
    mystr = "Static keyword"

    @staticmethod
    def helper(): ...              # static method: call as Foo.helper()

    @classmethod
    def create(cls): return cls()

from typing import Final, final
MAX: Final = 10                    # "final" is only a type-checker hint
@final
class Leaf: ...                    # cannot be subclassed (checked by type checkers)
# A tuple is immutable; a list bound to a "final" name can still be modified.
```

Generics (PECS: `? extends` / `? super`): use `typing.TypeVar` with `covariant=True` /
`contravariant=True`, or `Sequence[Fruit]` (read-only, covariant) vs `list[Fruit]` (invariant).

## Non-blocking I/O (Java NIO equivalents)

| Java NIO | Python |
|---|---|
| `Selector`, `SelectionKey.OP_READ/OP_WRITE` | `selectors.DefaultSelector`, `EVENT_READ` / `EVENT_WRITE` |
| `channel.configureBlocking(false)` | `sock.setblocking(False)` |
| `channel.register(selector, ops, attachment)` | `sel.register(sock, events, data)` |
| `selector.select(timeout)` | `sel.select(timeout)` → list of `(key, mask)` |
| `ByteBuffer` (flip/clear/compact) | `bytearray` / `memoryview`, `sock.recv_into(buf)` |
| scatter / gather | `sock.recvmsg_into([buf1, buf2])`, `sock.sendmsg([hdr, body])` |
| `FileChannel.transferTo` | `socket.sendfile(file)`, `os.sendfile` |
| async channels | `asyncio` (`asyncio.start_server`, `open_connection`) |

```python
import selectors, socket
sel = selectors.DefaultSelector()
srv = socket.socket(); srv.bind(("127.0.0.1", 8888)); srv.listen(); srv.setblocking(False)
sel.register(srv, selectors.EVENT_READ, data=None)
while True:
    for key, mask in sel.select(timeout=1):
        if key.data is None:                       # OP_ACCEPT
            conn, _ = key.fileobj.accept(); conn.setblocking(False)
            sel.register(conn, selectors.EVENT_READ, data=b"")
        else:                                      # OP_READ
            chunk = key.fileobj.recv(1024)
            if chunk: key.fileobj.sendall(chunk)
            else: sel.unregister(key.fileobj); key.fileobj.close()
```

Reading into a buffer at an offset (Java `read(byte[], offset, length)`):

```python
buf = bytearray(4096)
n = f.readinto(memoryview(buf)[offset:offset + length])   # returns bytes actually read - always check it
```
