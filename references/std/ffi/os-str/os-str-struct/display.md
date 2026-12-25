# `OsStr`: `display`

```rust
#[must_use = "this does not display the `OsStr`; it returns an object that can be displayed"]
pub fn display(&self) -> Display<'_>
```

`impl OsStr`. Stable since 1.87.0.

Returns an object that implements [`Display`](../../../../core/fmt/display-trait.md) for safely printing an
[`OsStr`](os-str-struct.md) that may contain non-Unicode data. This may perform lossy
conversion, depending on the platform.  If you would like an
implementation which escapes the [`OsStr`](os-str-struct.md) please use [`Debug`](../../../../core/fmt/debug-trait/debug-trait.md)
instead.

## Examples

```rust
use std::ffi::OsStr;

let s = OsStr::new("Hello, world!");
println!("{}", s.display());
```

Source: [`os_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ffi/os_str.rs#L1332).
