# `Path`: `display`

```rust
#[must_use = "this does not display the path, it returns an object that can be displayed"]
pub fn display(&self) -> Display<'_>
```

`impl Path`. Stable since 1.0.0.

Returns an object that implements [`Display`](../../../../core/fmt/display-trait.md) for safely printing paths
that may contain non-Unicode data. This may perform lossy conversion,
depending on the platform.  If you would like an implementation which
escapes the path please use [`Debug`](../../../../core/fmt/debug-trait/debug-trait.md) instead.

## Examples

```rust
use std::path::Path;

let path = Path::new("/tmp/foo.rs");

println!("{}", path.display());
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L3306).
