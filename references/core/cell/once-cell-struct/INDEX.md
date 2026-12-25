# `std::cell::OnceCell` struct and its methods

- Open when a value is set once and then read by reference without run-time borrow checks. [`std::cell::OnceCell` struct](once-cell-struct.md).
- Open when declaring an empty write-once cell or one that already holds its value. [`OnceCell`: creating with `new`, `new_init` and `From`](new-and-from.md).
- Open when reading the value if it has been set, with `None` for an empty cell. [`OnceCell`: `get` and `get_mut`](get-and-get-mut.md).
- Open when a value is written a single time and a second write must be detected. [`OnceCell`: storing once with `set` and `try_insert`](set-and-try-insert.md).
- Open when a cached value should be computed by a closure on first access, including what reentrant initialization does. [`OnceCell`: `get_or_init` and `get_mut_or_init`](get-or-init-and-get-mut-or-init.md).
- Open when the initializing closure can fail and the error should reach the caller while the cell stays empty. [`OnceCell`: `get_or_try_init` and `get_mut_or_try_init`](get-or-try-init-and-get-mut-or-try-init.md).
- Open when the stored value is needed by ownership, or the cell should be reset so that it can be set again. [`OnceCell`: moving the value out with `take` and `into_inner`](take-and-into-inner.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
