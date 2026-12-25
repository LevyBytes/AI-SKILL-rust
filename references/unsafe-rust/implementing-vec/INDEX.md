# Example: Implementing Vec

- Open when choosing `NonNull<T>`, capacity and length as fields, and the variance they give. [Example: Implementing Vec: Layout](layout.md).
- Open when `new` should use `NonNull::dangling()`, or a failed allocation should call `handle_alloc_error`. [Allocating Memory: creating an empty `Vec` without allocating, and aborting when memory runs out](empty-vec-and-out-of-memory.md).
- Open when asking what LLVM assumes about pointer offsets within one allocation, or why empty allocations need care. [Why allocations are limited to `isize::MAX` bytes: `ptr::offset` and GEP inbounds](why-allocations-stay-within-isize-max.md).
- Open when writing `grow`, which doubles the capacity, or asking whether an offset by 0 is safe. [Growing the `Vec` allocation with `alloc` and `realloc`](growing-the-vec-allocation.md).
- Open when writing to and reading from the end with `ptr::write` and `ptr::read`. [Push and Pop](push-and-pop.md).
- Open when elements must be dropped before the buffer is freed. [Deallocating in `Drop`](deallocating.md).
- Open when the type should gain `len`, `first`, `iter` and other slice methods. [Deref to a slice](deref.md).
- Open when elements must shift with `ptr::copy` to open or close a gap. [Insert and Remove](insert-and-remove.md).
- Open when yielding elements by value from both ends. [Designing `IntoIter` with start and end pointers](designing-into-iter-with-start-and-end-pointers.md).
- Open when writing `next`, `next_back` and a destructor for unread elements. [Iterating both ways and dropping the rest](iterating-both-ways-and-dropping-the-rest.md).
- Open when two types repeat the same pointer, capacity and free logic. [`RawVec`: sharing allocation code](raw-vec.md).
- Open when a borrowing iterator needs the pointer pair of the owning one. [Drain: sharing iterator code in `RawValIter`](sharing-iterator-code-in-raw-val-iter.md).
- Open when finishing both iterators, with the length set to 0 against leaks. [`IntoIter` and `Drain` built on `RawValIter`](into-iter-and-drain-built-on-raw-val-iter.md).
- Open when the allocator must not be asked for zero bytes. [Handling Zero-Sized Types: Allocating Zero-Sized Types](allocating-zero-sized-types.md).
- Open when start and end pointers are equal although elements remain. [Iterating Zero-Sized Types](iterating-zero-sized-types.md).
- Open when wanting the complete growable array in one file. [The Final Code of `Vec`](the-final-code.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
