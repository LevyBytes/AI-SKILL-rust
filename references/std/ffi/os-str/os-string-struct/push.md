# `OsString`: `push`

```rust
pub fn push<T: AsRef<OsStr>>(&mut self, s: T)
```

`impl OsString`. Stable since 1.0.0.

Extends the string with the given [`&OsStr`](../os-str-struct/os-str-struct.md) slice.

## Examples

```rust
use std::ffi::OsString;

let mut os_string = OsString::from("foo");
os_string.push("bar");
assert_eq!(&os_string, "foobar");
```

Source: [`os_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ffi/os_str.rs#L253).
