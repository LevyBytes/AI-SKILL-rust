# `Path`: `ancestors`

```rust
pub fn ancestors(&self) -> Ancestors<'_>
```

`impl Path`. Stable since 1.28.0.

Produces an iterator over `Path` and its ancestors.

The iterator will yield the `Path` that is returned if the [`parent`](parent.md) method is used zero
or more times. If the [`parent`](parent.md) method returns [`None`](../../../../core/option/option-enum/option-enum.md), the iterator will do likewise.
The iterator will always yield at least one value, namely `Some(&self)`. Next it will yield
`&self.parent()`, `&self.parent().and_then(Path::parent)` and so on.

## Examples

```rust
use std::path::Path;

let mut ancestors = Path::new("/foo/bar").ancestors();
assert_eq!(ancestors.next(), Some(Path::new("/foo/bar")));
assert_eq!(ancestors.next(), Some(Path::new("/foo")));
assert_eq!(ancestors.next(), Some(Path::new("/")));
assert_eq!(ancestors.next(), None);

let mut ancestors = Path::new("../foo/bar").ancestors();
assert_eq!(ancestors.next(), Some(Path::new("../foo/bar")));
assert_eq!(ancestors.next(), Some(Path::new("../foo")));
assert_eq!(ancestors.next(), Some(Path::new("..")));
assert_eq!(ancestors.next(), Some(Path::new("")));
assert_eq!(ancestors.next(), None);
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L2676).
