# `core::sync` module: atomic types and `SyncView`

- Open when a type must be `Sync` although it holds a value that is not, such as a `Future`, and only exclusive access is needed. [`std::sync::SyncView` struct, with its methods and trait implementations](sync-view-struct/INDEX.md).
- Open when threads share a flag, counter or pointer through atomic operations, or when choosing an `Ordering` or a fence. [`std::sync::atomic` module: atomic types, memory orderings and fences](atomic/INDEX.md).
- Open when choosing what to use from `core::sync`: synchronization primitives. [`core::sync` module](sync-module.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
