# `std::sync::poison` module: `Mutex`, `RwLock`, `Condvar` and their guards

- Open when working with `Mutex`, a mutual exclusion primitive useful for protecting shared data. [`std::sync::poison::Mutex` struct](mutex-struct/INDEX.md).
- Open when working with `MutexGuard`, an RAII implementation of a "scoped lock" of a mutex. [`std::sync::poison::MutexGuard` struct, with its methods and its trait implementations](mutex-guard-struct/INDEX.md).
- Open when working with `RwLock`, a reader-writer lock. [`std::sync::poison::RwLock` struct, with its methods and its trait implementations](rw-lock-struct/INDEX.md).
- Open when working with `RwLockWriteGuard`: RAII structure used to release the exclusive write access of a lock when dropped. [`std::sync::poison::RwLockWriteGuard` struct, with its methods](rw-lock-write-guard-struct/INDEX.md).
- Open when a thread should sleep until another thread signals that shared state has changed. [`std::sync::poison::Condvar` struct, with its methods](condvar-struct/INDEX.md).
- Open when working with `PoisonError`, a type of error which can be returned whenever a lock is acquired. [`std::sync::poison::PoisonError` struct, with its methods](poison-error-struct/INDEX.md).
- Open when a thread panicked while holding a lock and other threads now get errors from it. [`std::sync::poison` module](poison-module.md).
- Open when working with `MappedMutexGuard`, an RAII mutex guard returned by `MutexGuard::map`, which can point to a subfield of the protected data. [`std::sync::poison::MappedMutexGuard` struct](mapped-mutex-guard-struct.md).
- Open when working with `MappedRwLockReadGuard`: RAII structure used to release the shared read access of a lock when dropped, which can point to a subfield of the protected data. [`std::sync::poison::MappedRwLockReadGuard` struct](mapped-rwlock-read-guard-struct.md).
- Open when working with `MappedRwLockWriteGuard`: RAII structure used to release the exclusive write access of a lock when dropped, which can point to a subfield of the protected data. [`std::sync::poison::MappedRwLockWriteGuard` struct](mapped-rwlock-write-guard-struct.md).
- Open when working with `RwLockReadGuard`: RAII structure used to release the shared read access of a lock when dropped. [`std::sync::poison::RwLockReadGuard` struct](rw-lock-read-guard-struct.md).
- Open when handling what `lock`, `read`, `write` and their `try_` forms return when the lock is poisoned or busy. [`LockResult`, `TryLockResult` and `TryLockError`](lock-result-try-lock-result-and-try-lock-error.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
