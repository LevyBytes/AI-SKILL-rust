# `Vec`: conversions

- Open when a vector built during constant evaluation must appear in the final value of a constant. [`Vec`: `const_make_global`](const-make-global.md).
- Open when a finished vector should drop its excess capacity, or become a `Box<[T; N]>` when its length fits. [`Vec`: conversion into boxed slices and arrays with `into_boxed_slice` and `into_array`](into-boxed-slice-and-into-array.md).
- Open when a vector's contents should live for the rest of the program as `&'static mut [T]`. [`Vec`: `leak`](leak.md).
- Open when a flat vector becomes a `Vec<[T; N]>`, or a vector of arrays becomes flat again. [`Vec`: grouping and flattening arrays with `into_chunks` and `into_flattened`](into-chunks-and-into-flattened.md).
- Open when a vector must have an exact length to become an array, or its bytes must be valid UTF-8 to become text. [`Vec`: `TryFrom` into `[T; N]`, `Box<[T; N]>` and `String`](try-from-vec-into-arrays-and-string.md).
- Open when a vector is turned into a heap or deque or back, and the cost in time and allocations matters. [`Vec`: `From` conversions with `BinaryHeap` and `VecDeque`](binary-heap-and-vec-deque-conversions.md).
- Open when a string gives up its bytes as a `Vec<u8>`, nonzero bytes become a C string, or a vector moves into an `Rc` slice. [`Vec`: `From` conversions with `CString`, `Rc<[T]>` and `String`](c-string-rc-and-string-conversions.md).
- Open when a vector moves into an `Arc` slice or a clone-on-write value, or a borrowed slice is cloned into a vector. [`Vec`: `From` conversions with `Arc<[T]>`, `Cow<[T]>` and slices](arc-cow-and-slice-conversions.md).
- Open when an owned or borrowed array, or a clone-on-write slice, becomes a vector. [`Vec`: `From` arrays and `Cow<[T]>`](from-arrays-and-cow.md).
- Open when a boxed slice and a vector exchange one allocation, or text is copied into a `Vec<u8>`. [`Vec`: `From` conversions with `Box<[T]>` and `&str`](boxed-slice-and-str-conversions.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
