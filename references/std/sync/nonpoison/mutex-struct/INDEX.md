# `std::sync::nonpoison::Mutex` struct, with its methods and its trait implementations

- Open when reading the declaration and main documentation of `Mutex`, a mutual exclusion primitive useful for protecting shared data that does not keep track of lock poisoning. [`std::sync::nonpoison::Mutex` struct](mutex-struct.md).
- Open when creating a mutex, including one in a `static`. [`nonpoison::Mutex`: `new`, `Default` and `From`](new-default-and-from.md).
- Open when copying out, overwriting or swapping the whole value behind a mutex without keeping a guard. [`nonpoison::Mutex`: `get_cloned`, `set` and `replace`](get-cloned-set-and-replace.md).
- Open when entering a critical section, and a busy lock should be waited for or skipped. [`nonpoison::Mutex`: `lock` and `try_lock`](lock-and-try-lock.md).
- Open when reaching the data in a mutex without locking, through ownership, `&mut` or a raw pointer. [`nonpoison::Mutex`: `into_inner`, `get_mut` and `data_ptr`](into-inner-get-mut-and-data-ptr.md).
- Open when changing the protected data inside a closure so that the lock is released right after it. [`nonpoison::Mutex`: `with_mut`](with-mut.md).
- Open when the compiler rejects sharing a mutex between threads because of the type inside it. [`nonpoison::Mutex`: `Send` and `Sync`](impl-send-and-sync.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
