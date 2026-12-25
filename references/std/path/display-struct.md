# `std::path::Display` struct

```rust
pub struct Display<'a> { /* private fields */ }
```

`std::path::Display`. Stable since 1.0.0.

Helper struct for safely printing paths with [`format!`](../../alloc/format-macro.md) and `{}`.

A [`Path`](path-struct/path-struct.md) might contain non-Unicode data. This `struct` implements the
[`Display`](../../core/fmt/display-trait.md) trait in a way that mitigates that. It is created by the
[`display`](path-struct/conversions/display.md) method on [`Path`](path-struct/path-struct.md). This may perform lossy
conversion, depending on the platform. If you would like an implementation
which escapes the path please use [`Debug`](../../core/fmt/debug-trait/debug-trait.md) instead.

## Examples

```rust
use std::path::Path;

let path = Path::new("/tmp/foo.rs");

println!("{}", path.display());
```

## Trait implementations

```rust
impl Debug for Display<'_>
impl Display for Display<'_>
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L3739).
