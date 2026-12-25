# `std::sync::ReentrantLock` struct, with its methods

- Open when reading the declaration and main documentation of `ReentrantLock`, a re-entrant mutual exclusion lock. [`std::sync::ReentrantLock` struct](reentrant-lock-struct.md).
- Open when `ReentrantLock` code must create a new re-entrant lock in an unlocked state ready for use. [`ReentrantLock`: `new`](new.md).
- Open when reaching the protected data without locking, through ownership, `&mut` or a raw pointer. [`ReentrantLock`: `into_inner`, `get_mut` and `data_ptr`](into-inner-get-mut-and-data-ptr.md).
- Open when `ReentrantLock` code must acquire the lock, blocking the current thread until it is able to do so. [`ReentrantLock`: `lock`](lock.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
