# `std::path::NormalizeError` struct

```rust
#[non_exhaustive]
pub struct NormalizeError;
```

`std::path::NormalizeError`. Nightly-only: `normalize_lexically`.

An error returned from [`Path::normalize_lexically`](path-struct/canonicalize-absolute-and-normalize.md#normalize_lexically) if a `..` parent reference
would escape the path.

## Trait implementations

```rust
impl Debug for NormalizeError
impl StructuralPartialEq for NormalizeError
impl PartialEq for NormalizeError
impl Display for NormalizeError
impl Error for NormalizeError
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L2376).
