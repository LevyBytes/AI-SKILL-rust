# `std::sync::poison::RwLock` struct, with its methods and its trait implementations

- Open when reading the declaration and main documentation of `RwLock`, a reader-writer lock. [`std::sync::poison::RwLock` struct](rw-lock-struct.md).
- Open when creating a reader-writer lock, including one in a `static`. [`RwLock`: `new`, `Default` and `From`](new-default-and-from.md).
- Open when copying out, overwriting or swapping the whole value behind a reader-writer lock without keeping a guard. [`RwLock`: `get_cloned`, `set` and `replace`](get-cloned-set-and-replace.md).
- Open when several threads read shared data at once, and a held write lock should be waited for or skipped. [`RwLock`: `read` and `try_read`](read-and-try-read.md).
- Open when one thread needs exclusive access to change shared data, waiting for readers or giving up. [`RwLock`: `write` and `try_write`](write-and-try-write.md).
- Open when a thread panicked while holding a reader-writer lock and later users must detect or repair that. [`RwLock`: `is_poisoned` and `clear_poison`](is-poisoned-and-clear-poison.md).
- Open when reaching the data in a reader-writer lock without locking, through ownership, `&mut` or a raw pointer. [`RwLock`: `into_inner`, `get_mut` and `data_ptr`](into-inner-get-mut-and-data-ptr.md).
- Open when a bound or conversion depends on which traits `RwLock` implements. [Traits implemented by `RwLock`](implemented-traits.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
