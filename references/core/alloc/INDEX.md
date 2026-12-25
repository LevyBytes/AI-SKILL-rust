# `std::alloc` in `core`: allocator traits and `Layout`

- Open when the default allocator of a whole program is implemented or replaced. [`std::alloc::GlobalAlloc` trait and its methods](global-alloc-trait/INDEX.md).
- Open when the size and alignment of a memory block must be computed, checked or read. [`std::alloc::Layout` struct and its methods](layout-struct/INDEX.md).
- Open when a collection should take its memory from a custom allocator, or such an allocator is written. [`std::alloc::Allocator` trait and its methods](allocator-trait/INDEX.md).
- Open when a type that implements `Allocator` should be registered with the `#[global_allocator]` attribute. [`std::alloc::GlobalAllocator` trait](global-allocator-trait.md).
- Open when a clone of an allocator must be able to free memory the original handed out. [`std::alloc::AllocatorClone` trait](allocator-clone-trait.md).
- Open when a pinned pointer or other long-lived block relies on an allocator that never reuses memory on its own. [`std::alloc::StaticAllocator` trait](static-allocator-trait.md).
- Open when building a memory layout fails because the size or alignment breaks the constructor's rules. [`LayoutError` and its deprecated alias `LayoutErr`](layout-error.md).
- Open when an allocator method reports exhausted memory or a request its arguments make impossible. [`std::alloc::AllocError` struct](alloc-error-struct.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
