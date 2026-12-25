# Closure types

- Open when asking what the compiler generates for a closure and its captured variables. [Closure types: the anonymous struct behind a closure](closure-types.md).
- Open when a closure borrows, mutably borrows or moves a variable, and the choice is unexpected. [Capture modes and unique immutable borrows in captures](capture-modes-and-unique-borrows.md).
- Open when a closure captures only a field, and overlapping captures are merged. [Capture precision and shared prefix](capture-paths-and-shared-prefixes.md).
- Open when a closure captures a reference and not the field behind it, which affects how long the closure can live. [Rightmost shared reference truncation, and capturing references in move contexts](truncation-at-references.md).
- Open when `let _ = x` inside a closure does not capture `x`. [Wildcard pattern bindings: `_` in patterns](capture-and-the-wildcard-pattern.md).
- Open when a closure uses one array element and captures the whole array, or skips fields with `..`. [Wildcard pattern bindings: rest patterns, arrays and slices](capture-and-rest-patterns-arrays-and-slices.md).
- Open when matching an enum or a range inside a closure captures a value although nothing is bound. [Capturing for discriminant reads, and capturing and range patterns](capturing-for-discriminant-and-range-reads.md).
- Open when matching the length of a slice inside a closure borrows it. [Capturing and slice patterns](capturing-and-slice-patterns.md).
- Open when a closure captures a raw pointer, a whole union or a whole packed struct. [Capture precision: raw pointer dereference, union fields and references into unaligned `struct`s](truncation-at-unsafe-and-unaligned-places.md).
- Open when a closure uses the contents of a box, and the whole box or only its inside is captured. [`Box` vs other `Deref` implementations in captures](box-vs-other-deref-implementations.md).
- Open when a closure is refused where `Fn` or a function pointer is expected. [Call traits and coercions: `Fn`, `FnMut`, `FnOnce` and `fn` pointers](call-traits-and-coercions.md).
- Open when an `async` closure does not satisfy `Fn` or `FnMut` because its future borrows from it. [Async closure traits: `AsyncFn`, `AsyncFnMut` and `AsyncFnOnce`](async-closure-traits.md).
- Open when a closure must be duplicated or sent to a thread, which depends on its captures. [Other traits of closures: `Clone`, `Copy`, `Send` and `Sync`](clone-copy-send-and-sync.md).
- Open when a closure owns part of a tuple or struct, and the parts are dropped at different times. [Drop order of captured fields](drop-order.md).
- Open when an older crate captures more than expected, or a closure changes on moving to 2021. [Edition 2018 and before: whole variables are captured](edition-2018-and-before.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
