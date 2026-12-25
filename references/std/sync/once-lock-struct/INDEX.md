# `std::sync::OnceLock` struct, with its methods and its trait implementations

- Open when reading the declaration and main documentation of `OnceLock`, a synchronization primitive which can nominally be written to only once. [`std::sync::OnceLock` struct](once-lock-struct.md).
- Open when declaring an empty cell in a `static`, or one that starts with a value. [`OnceLock`: `new`, `new_init`, `Default` and `From`](new-new-init-default-and-from.md).
- Open when reading the cell when it may still be empty. [`OnceLock`: `get` and `get_mut`](get-and-get-mut.md).
- Open when `OnceLock` code must block the current thread until the cell is initialized. [`OnceLock`: `wait`](wait.md).
- Open when storing a value once and handling the case that another thread was first. [`OnceLock`: `set` and `try_insert`](set-and-try-insert.md).
- Open when computing a global value on first use with a closure that cannot fail. [`OnceLock`: `get_or_init` and `get_mut_or_init`](get-or-init-and-get-mut-or-init.md).
- Open when computing a global value on first use can return an error and may be retried. [`OnceLock`: `get_or_try_init` and `get_mut_or_try_init`](get-or-try-init-and-get-mut-or-try-init.md).
- Open when moving the stored value out, and the cell is consumed or becomes empty again. [`OnceLock`: `into_inner` and `take`](into-inner-and-take.md).
- Open when unsafe code already knows the cell is full and skips the check. [`OnceLock`: `get_unchecked` and `get_unchecked_mut`](get-unchecked-and-get-unchecked-mut.md).
- Open when `OnceLock` is used through `PartialEq`: equality for two `OnceLock`s. [`OnceLock` implementations of `PartialEq`](impl-partial-eq.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
