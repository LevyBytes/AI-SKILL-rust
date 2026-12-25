# `std::marker::Copy` trait

- Open when a value should stay usable after an assignment, where the default is a move. [`std::marker::Copy` trait](copy-trait.md).
- Open when `#[derive(Copy, Clone)]` is added, or its `T: Copy` bound on generic types is unwanted. [`Copy`: by derive or by hand](implementing-copy.md).
- Open when it is unclear why copies are implicit while `.clone()` is written out. [`Copy`: difference from `Clone`](difference-from-clone.md).
- Open when a field such as `Vec` prevents the derive, or a public type may or may not promise it. [`Copy`: which types can, cannot and should implement it](types-that-can-cannot-and-should-be-copy.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
