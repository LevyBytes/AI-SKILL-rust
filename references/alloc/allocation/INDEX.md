# `std::alloc` functions and `Global`, defined in `alloc`

- Open when code passes `Global` as an `Allocator`, or mixes it with the free functions `alloc` and `dealloc`. [`alloc::alloc` module and its `Global` allocator](global-allocator-wrapper.md).
- Open when code must allocate memory with the global allocator. [`std::alloc::alloc` function](alloc-function.md).
- Open when code must deallocate memory with the global allocator. [`std::alloc::dealloc` function](dealloc-function.md).
- Open when code must reallocate memory with the global allocator. [`std::alloc::realloc` function](realloc-function.md).
- Open when code must allocate zero-initialized memory with the global allocator. [`std::alloc::alloc_zeroed` function](alloc-zeroed-function.md).
- Open when code must signal a memory allocation error. [`std::alloc::handle_alloc_error` function](handle-alloc-error-function.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
