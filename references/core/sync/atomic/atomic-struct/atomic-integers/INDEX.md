# Atomic integers: methods

Each method has one page for all types, written out for `i64`, or for `u64` where the types differ.

- Open when a foreign function takes a pointer to the plain type instead of a reference to the atomic. [Atomic integers: raw pointer to the value with `as_ptr`](as-ptr.md).
- Open when old code calls it and its ordering must be split into a success and a failure ordering. [Atomic integers: deprecated `compare_and_swap` and its replacement](compare-and-swap.md).
- Open when an example of `compare_and_swap` with values of `i128` or `u128` is needed. [Atomic integers: examples of `compare_and_swap` for `i128` and `u128`](compare-and-swap-examples.md).
- Open when the code retries anyway, since this call may fail even though the comparison succeeds. [Atomic integers: conditional store in a loop with `compare_exchange_weak`](compare-exchange-weak.md).
- Open when an example of `compare_exchange_weak` with values of `i128` or `u128` is needed. [Atomic integers: examples of `compare_exchange_weak` for `i128` and `u128`](compare-exchange-weak-examples.md).
- Open when a value may be stored only while the current one equals an expected value, and the caller must know whether it was. [Atomic integers: conditional store with `compare_exchange`](compare-exchange.md).
- Open when an example of `compare_exchange` with values of `i128` or `u128` is needed. [Atomic integers: examples of `compare_exchange` for `i128` and `u128`](compare-exchange-examples.md).
- Open when threads raise or lower a shared counter, which wraps on overflow, and need the previous value: `fetch_add`. [Atomic integers: `fetch_add`](fetch-add.md).
- Open when threads raise or lower a shared counter, which wraps on overflow, and need the previous value: `fetch_sub`. [Atomic integers: `fetch_sub`](fetch-sub.md).
- Open when threads mask bits in a shared integer, with or without inverting the result, and the previous value is needed: `fetch_and`. [Atomic integers: `fetch_and`](fetch-and.md).
- Open when threads mask bits in a shared integer, with or without inverting the result, and the previous value is needed: `fetch_nand`. [Atomic integers: `fetch_nand`](fetch-nand.md).
- Open when threads record the largest number seen so far and need the previous one. [Atomic integers: keeping the largest value with `fetch_max`](fetch-max.md).
- Open when threads record the smallest number seen so far and need the previous one. [Atomic integers: keeping the smallest value with `fetch_min`](fetch-min.md).
- Open when threads turn on or flip bits in a shared integer, and the previous value is needed: `fetch_or`. [Atomic integers: `fetch_or`](fetch-or.md).
- Open when threads turn on or flip bits in a shared integer, and the previous value is needed: `fetch_xor`. [Atomic integers: `fetch_xor`](fetch-xor.md).
- Open when memory behind a raw pointer must be read or written atomically, and its alignment, validity and other accesses need checking: `from_ptr`. [Atomic integers: `from_ptr`](from-ptr.md).
- Open when memory behind a raw pointer must be read or written atomically, and its alignment, validity and other accesses need checking: `from_ptr_raw`. [Atomic integers: `from_ptr_raw`](from-ptr-raw.md).
- Open when an exclusive reference exists, so plain access needs no ordering, or a plain variable should be shared atomically for a while: `get_mut`. [Atomic integers: `get_mut`](get-mut.md).
- Open when an exclusive reference exists, so plain access needs no ordering, or a plain variable should be shared atomically for a while: `from_mut`. [Atomic integers: `from_mut`](from-mut.md).
- Open when threads fill a buffer atomically that is a plain slice before or after: `get_mut_slice`. [Atomic integers: `get_mut_slice`](get-mut-slice.md).
- Open when threads fill a buffer atomically that is a plain slice before or after: `from_mut_slice`. [Atomic integers: `from_mut_slice`](from-mut-slice.md).
- Open when the integer is only read or replaced, and an `Ordering` must be chosen that the call accepts without a panic: `load`. [Atomic integers: `load`](load.md).
- Open when the integer is only read or replaced, and an `Ordering` must be chosen that the call accepts without a panic: `store`. [Atomic integers: `store`](store.md).
- Open when reading I/O memory or a device register, where the access must not be removed or reordered. [Atomic integers: volatile read with `load_volatile`](load-volatile.md).
- Open when an atomic starts from a plain value, or when the value is taken out after sharing ends. [Atomic integers: creating and unwrapping with `new` and `into_inner`](new-and-into-inner.md).
- Open when writing I/O memory or a device register, where the access must not be removed or reordered. [Atomic integers: volatile write with `store_volatile`](store-volatile.md).
- Open when a new value is stored and the old one is needed, as a single step. [Atomic integers: replacing the integer with `swap`](swap.md).
- Open when a read, compute and compare-exchange loop should stop when the closure returns `None`: `fetch_update`. [Atomic integers: `fetch_update`](fetch-update.md).
- Open when a read, compute and compare-exchange loop should stop when the closure returns `None`: `try_update`. [Atomic integers: `try_update`](try-update.md).
- Open when every new value is computed from the current one and the closure always returns one. [Atomic integers: updating through a closure with `update`](update.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
