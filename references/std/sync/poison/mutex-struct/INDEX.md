# `std::sync::poison::Mutex` struct

- Open when sharing data between threads with `Arc`, using a poisoned mutex or releasing a guard early. [`std::sync::Mutex`: declaration and examples](mutex-struct-and-examples.md).
- Open when `lock` returns an error after a panic, or asking which panics go unnoticed and why `unsafe` code cannot rely on it. [`std::sync::Mutex`: poisoning](poisoning.md).
- Open when creating a mutex, including one in a `static`. [`Mutex`: `new`, `Default` and `From`](new-default-and-from.md).
- Open when copying out, overwriting or swapping the whole value behind a mutex without keeping a guard. [`Mutex`: `get_cloned`, `set` and `replace`](get-cloned-set-and-replace.md).
- Open when entering a critical section, and a busy lock should be waited for or skipped. [`Mutex`: `lock` and `try_lock`](lock-and-try-lock.md).
- Open when a thread panicked while holding a mutex and later users must detect or repair that. [`Mutex`: `is_poisoned` and `clear_poison`](is-poisoned-and-clear-poison.md).
- Open when reaching the data in a mutex without locking, through ownership, `&mut` or a raw pointer. [`Mutex`: `into_inner`, `get_mut` and `data_ptr`](into-inner-get-mut-and-data-ptr.md).
- Open when the compiler rejects sharing a mutex between threads because of the type inside it. [`Mutex`: `Send` and `Sync`](impl-send-and-sync.md).
- Open when a bound or conversion depends on which traits `Mutex` implements. [Traits implemented by `Mutex`](implemented-traits.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
