# `std::sync::nonpoison` module: `Mutex`, `RwLock`, `Condvar` and their guards

- Open when working with `Mutex`, a mutual exclusion primitive useful for protecting shared data that does not keep track of lock poisoning. [`std::sync::nonpoison::Mutex` struct, with its methods and its trait implementations](mutex-struct/INDEX.md).
- Open when working with `MutexGuard`, an RAII implementation of a "scoped lock" of a mutex. [`std::sync::nonpoison::MutexGuard` struct, with its methods and its trait implementations](mutex-guard-struct/INDEX.md).
- Open when working with `RwLock`, a reader-writer lock that does not keep track of lock poisoning. [`std::sync::nonpoison::RwLock` struct, with its methods](rw-lock-struct/INDEX.md).
- Open when working with `RwLockWriteGuard`: RAII structure used to release the exclusive write access of a lock when dropped. [`std::sync::nonpoison::RwLockWriteGuard` struct, with its methods](rw-lock-write-guard-struct/INDEX.md).
- Open when a thread should sleep until another thread signals that shared state has changed. [`std::sync::nonpoison::Condvar` struct, with its methods](condvar-struct/INDEX.md).
- Open when choosing what to use from `std::sync::nonpoison`: non-poisoning synchronous locks. [`std::sync::nonpoison` module](nonpoison-module.md).
- Open when handling a `try_lock`, `try_read` or `try_write` that found the lock taken. [`nonpoison::TryLockResult` and `WouldBlock`](try-lock-result-and-would-block.md).
- Open when working with `MappedMutexGuard`, an RAII mutex guard returned by `MutexGuard::map`, which can point to a subfield of the protected data. [`std::sync::nonpoison::MappedMutexGuard` struct](mapped-mutex-guard-struct.md).
- Open when working with `MappedRwLockReadGuard`: RAII structure used to release the shared read access of a lock when dropped, which can point to a subfield of the protected data. [`std::sync::nonpoison::MappedRwLockReadGuard` struct](mapped-rwlock-read-guard-struct.md).
- Open when working with `MappedRwLockWriteGuard`: RAII structure used to release the exclusive write access of a lock when dropped, which can point to a subfield of the protected data. [`std::sync::nonpoison::MappedRwLockWriteGuard` struct](mapped-rwlock-write-guard-struct.md).
- Open when working with `RwLockReadGuard`: RAII structure used to release the shared read access of a lock when dropped. [`std::sync::nonpoison::RwLockReadGuard` struct](rw-lock-read-guard-struct.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
