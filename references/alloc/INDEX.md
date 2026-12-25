# Allocation library (`alloc`)

[Area overview](README.md).

- Open when unsafe code asks the global allocator for memory, resizes or frees it, or reports that none is left. [`std::alloc` functions and `Global`, defined in `alloc`](allocation/INDEX.md).
- Open when working with `Cow`, a clone-on-write smart pointer. [`std::borrow::Cow` enum, with its methods and its trait implementations](cow-enum/INDEX.md).
- Open when a value is owned through a pointer to the heap, or the layout and aliasing rules of `Box` matter. [`std::boxed` module: `Box` and `ThinBox`](boxed/INDEX.md).
- Open when handling text that is mostly UTF-8 but may hold other bytes: owning it or converting it to a `String`. [`std::bstr` module: `ByteString` and `ByteStr::to_string`](bstr/INDEX.md).
- Open when storing data in a queue, a sorted map or set, a priority queue or a linked list, or handling a `TryReserveError`. [`std::collections` part of `alloc`: `VecDeque`, `BTreeMap`, `BTreeSet`, `BinaryHeap` and `LinkedList`](collections/INDEX.md).
- Open when using `alloc::ffi::c_str`, including `CString`, `IntoStringError`, `NulError` and `FromVecWithNulError`: `CString` and its related types. [`alloc::ffi::c_str` module](ffi-c-str/INDEX.md).
- Open when writing or reading the `{}` syntax of `format!`, `println!` and `write!`: arguments, width, precision, flags and traits. [`std::fmt` module: format strings](fmt/INDEX.md).
- Open when reading from any source, buffering input or output, going over lines, or creating and unwrapping an `io::Error`. [`std::io` part of `alloc`: `Read`, `BufRead` and buffered readers and writers](io/INDEX.md).
- Open when a value needs several owners within one thread, or a reference that does not keep it alive. [`std::rc` module: `Rc`, `Weak` and `UniqueRc`](rc/INDEX.md).
- Open when a slice is sorted stably, copied into a vector, repeated, joined or concatenated. [`std::slice` part of `alloc`: slice methods that allocate](slice/INDEX.md).
- Open when a new string is made from a string slice: other case, replaced text or repetition. [`std::str` part of `alloc`: `str` methods that allocate](str/INDEX.md).
- Open when using `std::string`, including `String`, `ToString`, `Drain` and `FromUtf16Error`: a UTF-8–encoded, growable string. [`std::string` module](string/INDEX.md).
- Open when a value needs several owners across threads, or a reference that does not keep it alive. [`std::sync` part of `alloc`: `Arc`, `Weak` and `UniqueArc`](sync/INDEX.md).
- Open when using `alloc::task`, including `Wake`, `LocalWake`, `waker_fn` and `local_waker_fn`: types and Traits for working with asynchronous tasks. [`alloc::task` module](task/INDEX.md).
- Open when using `std::vec`, including `Vec`, `ExtractIf`, `Splice` and `PeekMut`: a contiguous growable array type with heap-allocated contents, written `Vec<T>`. [`std::vec` module](vec/INDEX.md).
- Open when `no_std` code needs heap allocation, smart pointers or collections and imports `alloc` directly. [`alloc` crate](alloc-crate.md).
- Open when owned data is made from borrowed data with `to_owned` or `clone_into`, or a type should offer that itself. [`std::borrow` module and the `ToOwned` trait](borrow-module-and-to-owned.md).
- Open when text passes between Rust and C and encoding, nul terminators or the choice of `CString` or `CStr` matter. [`alloc::ffi` module: how C strings differ from Rust strings](ffi-module-and-c-strings.md).
- Open when reading how the implementation of `vec!` moves its argument into a box without extra copies. [`alloc::intrinsics` module: `write_box_via_move`](intrinsics-module.md).
- Open when a vector is written as a list of values or as one value repeated a number of times. [`vec!` macro](vec-macro.md).
- Open when a `String` is built from a format string and run-time values. [`format!` macro](format-macro.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
