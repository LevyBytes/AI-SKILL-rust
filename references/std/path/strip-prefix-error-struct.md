# `std::path::StripPrefixError` struct

```rust
pub struct StripPrefixError(/* private fields */);
```

`std::path::StripPrefixError`. Stable since 1.7.0.

An error returned from [`Path::strip_prefix`](path-struct/splitting/strip-prefix-and-trim-prefix.md#strip_prefix) if the prefix was not found.

This `struct` is created by the [`strip_prefix`](path-struct/splitting/strip-prefix-and-trim-prefix.md#strip_prefix) method on [`Path`](path-struct/path-struct.md).
See its documentation for more.

## Trait implementations

```rust
impl Debug for StripPrefixError
impl Clone for StripPrefixError
impl StructuralPartialEq for StripPrefixError
impl PartialEq for StripPrefixError
impl Eq for StripPrefixError
impl Display for StripPrefixError
impl Error for StripPrefixError
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L2369).
