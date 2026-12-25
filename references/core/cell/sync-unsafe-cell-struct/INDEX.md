# `std::cell::SyncUnsafeCell` struct and its methods

- Open when an `UnsafeCell` must be shared between threads and the code brings its own synchronization. [`std::cell::SyncUnsafeCell` struct](sync-unsafe-cell-struct.md).
- Open when a value that unsafe code will share is wrapped or taken back out. [`SyncUnsafeCell`: `new`, `Default`, `From` and `into_inner`](creating-and-into-inner.md).
- Open when unsafe code reads or writes the contents and must choose a pointer or a reference. [`SyncUnsafeCell`: access with `get`, `get_mut` and `raw_get`](get-get-mut-and-raw-get.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
