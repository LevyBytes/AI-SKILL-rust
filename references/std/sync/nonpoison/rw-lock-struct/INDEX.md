# `std::sync::nonpoison::RwLock` struct, with its methods

- Open when reading the declaration and main documentation of `RwLock`, a reader-writer lock that does not keep track of lock poisoning. [`std::sync::nonpoison::RwLock` struct](rw-lock-struct.md).
- Open when creating a reader-writer lock, including one in a `static`. [`nonpoison::RwLock`: `new`, `Default` and `From`](new-default-and-from.md).
- Open when copying out, overwriting or swapping the whole value behind a reader-writer lock without keeping a guard. [`nonpoison::RwLock`: `get_cloned`, `set` and `replace`](get-cloned-set-and-replace.md).
- Open when several threads read shared data at once, and a held write lock should be waited for or skipped. [`nonpoison::RwLock`: `read` and `try_read`](read-and-try-read.md).
- Open when one thread needs exclusive access to change shared data, waiting for readers or giving up. [`nonpoison::RwLock`: `write` and `try_write`](write-and-try-write.md).
- Open when reaching the data in a reader-writer lock without locking, through ownership, `&mut` or a raw pointer. [`nonpoison::RwLock`: `into_inner`, `get_mut` and `data_ptr`](into-inner-get-mut-and-data-ptr.md).
- Open when reading or changing the protected data inside a closure so that the lock is released right after it. [`nonpoison::RwLock`: `with` and `with_mut`](with-and-with-mut.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
