# `std::alloc::GlobalAlloc` trait and its methods

- Open when implementing a program-wide allocator and checking what it must never do, such as unwinding or calling `std` features that allocate. [`std::alloc::GlobalAlloc` trait, its safety contract and re-entrance, and the `core::alloc` module](global-alloc-trait.md).
- Open when a static should replace the default allocator of a program. [`GlobalAlloc`: the `#[global_allocator]` attribute](the-global-allocator-attribute.md).
- Open when a global allocator returns a new block for a layout, uninitialized or zeroed, or null on failure. [`GlobalAlloc`: `alloc` and `alloc_zeroed`](alloc-and-alloc-zeroed.md).
- Open when a global allocator frees a block and the caller must pass the pointer and layout it was allocated with. [`GlobalAlloc`: `dealloc`](dealloc.md).
- Open when a global allocator resizes an existing block, or when checking which pointer stays valid after success and failure. [`GlobalAlloc`: `realloc`](realloc.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
