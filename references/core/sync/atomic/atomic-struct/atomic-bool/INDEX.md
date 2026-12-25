# `AtomicBool` methods

- Open when an atomic starts from a plain value, or when the value is taken out after sharing ends. [`AtomicBool`: creating and unwrapping with `new` and `into_inner`](new-and-into-inner.md).
- Open when the `bool` is only read or replaced, and an `Ordering` must be chosen that the call accepts without a panic. [`AtomicBool`: reading and writing with `load` and `store`](load-and-store.md).
- Open when a new value is stored and the old one is needed, as a single step. [`AtomicBool`: replacing the `bool` with `swap`](swap.md).
- Open when a value may be stored only while the current one equals an expected value, and the caller must know whether it was. [`AtomicBool`: conditional store with `compare_exchange`](compare-exchange.md).
- Open when the code retries anyway, since this call may fail even though the comparison succeeds. [`AtomicBool`: conditional store in a loop with `compare_exchange_weak`](compare-exchange-weak.md).
- Open when old code calls it and its ordering must be split into a success and a failure ordering. [`AtomicBool`: deprecated `compare_and_swap` and its replacement](compare-and-swap.md).
- Open when a flag is turned on or flipped by a condition, and the previous value is needed. [`AtomicBool`: setting and toggling a flag with `fetch_or` and `fetch_xor`](fetch-or-and-fetch-xor.md).
- Open when a flag is combined with a condition that can turn it off, or with the inverse, and the previous value is needed. [`AtomicBool`: logical "and" and "nand" with `fetch_and` and `fetch_nand`](fetch-and-and-fetch-nand.md).
- Open when a flag is inverted whatever its value, and the previous value is needed. [`AtomicBool`: flipping the flag with `fetch_not`](fetch-not.md).
- Open when every new value is computed from the current one and the closure always returns one. [`AtomicBool`: updating through a closure with `update`](update.md).
- Open when a read, compute and compare-exchange loop should stop when the closure returns `None`. [`AtomicBool`: updating through a closure that may decline with `try_update` and its old name `fetch_update`](try-update-and-fetch-update.md).
- Open when memory behind a raw pointer must be read or written atomically, and its alignment, validity and other accesses need checking. [`AtomicBool`: atomic access through a raw pointer with `from_ptr` and `from_ptr_raw`](from-ptr-and-from-ptr-raw.md).
- Open when an exclusive reference exists, so plain access needs no ordering, or a plain variable should be shared atomically for a while. [`AtomicBool`: switching between atomic and plain access with `get_mut` and `from_mut`](get-mut-and-from-mut.md).
- Open when threads fill a buffer atomically that is a plain slice before or after. [`AtomicBool`: switching a slice between atomic and plain access with `get_mut_slice` and `from_mut_slice`](get-mut-slice-and-from-mut-slice.md).
- Open when reading I/O memory or a device register, where the access must not be removed or reordered. [`AtomicBool`: volatile read with `load_volatile`](load-volatile.md).
- Open when writing I/O memory or a device register, where the access must not be removed or reordered. [`AtomicBool`: volatile write with `store_volatile`](store-volatile.md).
- Open when a foreign function takes a pointer to the plain type instead of a reference to the atomic. [`AtomicBool`: raw pointer to the value with `as_ptr`](as-ptr.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
