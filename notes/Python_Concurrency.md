# Python Concurrency

A Python rewrite of the original *Java Concurrency* notes: each Java concept next to its
Python counterpart, plus the points where Python behaves differently.

## 0. The big difference: the GIL

* In CPython, the **Global Interpreter Lock** lets only one thread execute Python bytecode at a time.
  * **Threads** (`threading`, `ThreadPoolExecutor`) help with **I/O-bound** work (network, disk, sleeping).
  * **Processes** (`multiprocessing`, `ProcessPoolExecutor`) are needed for **CPU-bound** parallelism.
  * **`asyncio`** gives single-threaded concurrency for many I/O tasks (the Python counterpart of NIO selectors).
  * Free-threaded CPython builds (3.13+, `python3.13t`) can run without the GIL. Code must still be correctly synchronized.
* The GIL does **not** make your code thread-safe: `counter += 1` is a read-modify-write
  made of several bytecodes, and a thread switch can happen between them. Protect compound operations with a lock.
* There is no `volatile` and no Java-style memory model to reason about. Under the GIL, a write
  becomes visible to other threads. Visibility is not the problem; atomicity of compound actions is.

## 1. Locks

| Java | Python |
|---|---|
| `synchronized (obj) { ... }` (intrinsic, reentrant) | `with rlock:` where `rlock = threading.RLock()` |
| `ReentrantLock` | `threading.RLock()` (reentrant); `threading.Lock()` is **non-reentrant** |
| `lock.lock(); try {...} finally {lock.unlock();}` | `with lock: ...` (released on normal exit and on exception) |
| `tryLock(timeout)` | `lock.acquire(timeout=1.0)` → `True/False` |
| fair lock | not available; `Lock` makes no fairness guarantee |
| `ReentrantReadWriteLock` | not in stdlib; build from `Condition` (see below) |

**Reentrancy:** a thread that already holds an `RLock` can acquire it again (an internal counter tracks
the owner thread and the hold count). Acquiring a plain `Lock` twice from the same thread **deadlocks**.

Never hold a lock during long operations such as network or console I/O.

```python
import threading

class Counter:
    def __init__(self):
        self._lock = threading.Lock()
        self._value = 0

    def increment(self):            # "synchronized method"
        with self._lock:
            self._value += 1
            return self._value
```

## 2. wait / notify → `threading.Condition`

```python
cond = threading.Condition()        # owns an RLock by default; Condition(lock) to share one lock

# waiting side ("guarded method")
with cond:
    while not condition_holds():    # ALWAYS loop: protects against spurious wakeups
        cond.wait()                 # releases the lock while waiting, re-acquires before returning
    do_action()
# same thing, shorter:
with cond:
    cond.wait_for(condition_holds, timeout=5)   # returns the predicate's last value

# notifying side
with cond:
    change_state()
    cond.notify()                   # wake one waiter  (signal / notify)
    cond.notify_all()               # wake all waiters (signalAll / notifyAll)
```

* `wait()` / `notify()` must be called while holding the condition's lock, just like Java's
  `Object.wait()` inside `synchronized`. Otherwise Python raises `RuntimeError`.
* Being woken up does not mean the thread runs: it first has to re-acquire the lock.
* Several conditions can share **one** lock to wake exactly the right kind of thread
  (Java `lock.newCondition()` called multiple times):

```python
lock = threading.Lock()
not_empty = threading.Condition(lock)
not_full = threading.Condition(lock)
```

`cond.wait(timeout)` returns `False` if it timed out (Java's `awaitUntil` returns `true` if the deadline was *not* reached).

## 3. sleep vs wait, join, interrupt

* `time.sleep(s)` gives up the CPU but **keeps** any lock the thread holds. `cond.wait()` **releases** the lock.
* `t.join(timeout=None)` blocks until thread `t` has finished.
* Python has no `Thread.interrupt()`. Use a cooperative `threading.Event` as the stop flag:

```python
stop = threading.Event()
def worker():
    while not stop.is_set():
        ...
        stop.wait(0.5)       # interruptible sleep
stop.set()
```

## 4. Creating threads (Runnable / Thread / FutureTask)

```python
# (1) pass a callable  (Runnable)
t = threading.Thread(target=fn, args=(1, 2), daemon=True); t.start(); t.join()

# (2) subclass Thread and override run()
class MyThread(threading.Thread):
    def run(self): ...

# (3) need a return value -> Future (FutureTask / Callable)
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(max_workers=10) as pool:       # Executors.newFixedThreadPool(10)
    future = pool.submit(lambda: "Hello World")
    result = future.result()                           # waits for the task (future.get())
```

**Future callbacks (CompletableFuture):** `future.add_done_callback(fn)` runs `fn(future)` when the task
finishes, so there is no need to poll `done()` or block on `result()`. With `asyncio`, chain coroutines with `await`.

## 5. Synchronizers

| Java | Python |
|---|---|
| `Semaphore(n)` / `acquire()` / `release()` | `threading.Semaphore(n)` / `BoundedSemaphore(n)`; usable as `with sem:` |
| `CountDownLatch` | `threading.Event` for a count of 1; otherwise a `Condition` + counter (see the cheat sheet) |
| `CyclicBarrier(n)` | `threading.Barrier(n)` |
| `AtomicInteger` | no equivalent: lock + int, or `itertools.count()` (its `next()` is atomic in CPython) |
| `AtomicReference.compareAndSet` | write a CAS method guarded by a lock |
| `AtomicStampedReference` (ABA) | store `(value, version)` and compare both under the lock |

**CAS drawbacks (they apply to any language):** (1) CAS covers only one variable. (2) A spinning CAS
burns CPU. (3) The ABA problem, solved by adding a version stamp.

## 6. Queues

| Java | Python |
|---|---|
| `ArrayBlockingQueue(n)` | `queue.Queue(maxsize=n)` |
| `LinkedBlockingQueue` | `queue.Queue()` (unbounded) |
| `PriorityBlockingQueue` | `queue.PriorityQueue()` |
| `LinkedBlockingDeque` / stack | `queue.LifoQueue()` |
| `ConcurrentLinkedQueue` / `Deque` (non-blocking) | `collections.deque`: `append` / `popleft` are thread-safe |
| `DelayQueue` | `sched` module, or `PriorityQueue` of `(deadline, item)` + `Condition.wait(timeout)` |
| `offer(e, timeout)` / `poll(timeout)` | `q.put(e, timeout=t)` / `q.get(timeout=t)` (raise `queue.Full` / `queue.Empty`) |

* **Blocking queue:** a producer waits for free space and a consumer waits for an item.
* **Non-blocking:** returns immediately (`q.get_nowait()` raises `queue.Empty`).
* For multiprocessing, use `multiprocessing.Queue`. For asyncio, use `asyncio.Queue`.

## 7. Concurrent collections

* `dict`/`list`/`set` single operations (`d[k] = v`, `lst.append(x)`) are atomic in CPython,
  but **compound** operations (check-then-act, iterate-while-modifying) are not. Wrap them in a lock.
* Iterating a dict while another thread modifies it raises `RuntimeError: dictionary changed size during iteration`.
  Take a snapshot under the lock (`items = list(d.items())`), the copy-on-write idea.
* A copy-on-write list in Python means replacing the whole list under a lock: `self.items = self.items + [x]`.
  Readers keep iterating over the old object.

## 8. Read-write lock (ReentrantReadWriteLock)

Readers share the lock and writers get exclusive access:

```python
class ReadWriteLock:
    def __init__(self):
        self._cond = threading.Condition()
        self._readers = 0
        self._writer = False

    def acquire_read(self):
        with self._cond:
            self._cond.wait_for(lambda: not self._writer)
            self._readers += 1

    def release_read(self):
        with self._cond:
            self._readers -= 1
            if self._readers == 0:
                self._cond.notify_all()

    def acquire_write(self):
        with self._cond:
            self._cond.wait_for(lambda: not self._writer and self._readers == 0)
            self._writer = True

    def release_write(self):
        with self._cond:
            self._writer = False
            self._cond.notify_all()
```

Why a read lock can't be upgraded to a write lock: the read lock is shared, and another thread
may also hold it. Two readers that both try to upgrade wait for each other forever.

## 9. Language-independent concepts (kept from the original notes)

* **Thread safety:** stateless objects are always thread-safe. Compound actions ("read-modify-write",
  "check-then-act") must be atomic. Update all related state variables in a single atomic operation.
* **Visibility / reordering:** without synchronization, compilers and CPUs can reorder operations, and
  caches can hold stale values. Locking provides both mutual exclusion and visibility.
* **Spinlock vs blocking lock:** a spinlock busy-waits in user mode (no context switch, wastes CPU).
  A blocking lock parks the thread in the kernel (context-switch cost).
* **Cache line, false sharing:** CPUs that modify different variables in the same cache line keep invalidating
  each other's cache. Pad the data or separate it (in Python this matters for `multiprocessing.shared_memory` / numpy).
* **Lock kinds:** reentrant, optimistic (CAS / versioning) vs pessimistic (mutex), fair vs non-fair,
  exclusive vs shared (read-write).
* **Deadlock conditions:** mutual exclusion, hold-and-wait, no preemption, circular wait.
  Acquire locks in a fixed global order, or use `acquire(timeout=...)`.
* **Measuring context switches:** `vmstat`, `pidstat -w`, `perf`.
