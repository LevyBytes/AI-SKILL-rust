# `std::alloc::Allocator` trait and its methods

- Open when writing a custom allocator and checking what an implementation must guarantee about the blocks it returns. [`std::alloc::Allocator` trait and its safety contract](allocator-trait.md).
- Open when memory from one allocator value should be freed through another, such as a clone or a reference. [`Allocator`: equivalent allocators](equivalent-allocators.md).
- Open when unsafe code must know when a block stops being usable, or which layout may be passed for it. [`Allocator`: currently allocated, invalidated and fitting memory blocks](allocated-invalidated-and-fitting-blocks.md).
- Open when a custom allocator hands out a new memory block, uninitialized or filled with zeros. [`Allocator`: `allocate` and `allocate_zeroed`](allocate-and-allocate-zeroed.md).
- Open when a memory block goes back to the allocator that produced it, with a layout that fits. [`Allocator`: `deallocate`](deallocate.md).
- Open when an existing memory block must become larger, keeping its contents and optionally zeroing the added bytes. [`Allocator`: `grow` and `grow_zeroed`](grow-and-grow-zeroed.md).
- Open when an existing memory block must become smaller while its remaining contents stay. [`Allocator`: `shrink`](shrink.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
