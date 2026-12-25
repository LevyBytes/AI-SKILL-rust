# `std::path::Ancestors` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct Ancestors<'a> { /* private fields */ }
```

`std::path::Ancestors`. Stable since 1.28.0.

An iterator over [`Path`](path-struct/path-struct.md) and its ancestors.

This `struct` is created by the [`ancestors`](path-struct/splitting/ancestors.md) method on [`Path`](path-struct/path-struct.md).
See its documentation for more.

## Examples

```rust
use std::path::Path;

let path = Path::new("/foo/bar");

for ancestor in path.ancestors() {
    println!("{}", ancestor.display());
}
```

## Trait implementations

```rust
impl<'a> Copy for Ancestors<'a>
impl<'a> Clone for Ancestors<'a>
impl<'a> Debug for Ancestors<'a>
impl<'a> Iterator for Ancestors<'a>
impl FusedIterator for Ancestors<'_>
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L1125).
