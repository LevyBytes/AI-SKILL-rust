# `OsStr`: `TryFrom` into `&str`

```rust
impl<'a> TryFrom<&'a OsStr> for &'a str {
    fn try_from(value: &'a OsStr) -> Result<Self, Self::Error>;
}
```

Stable since 1.72.0.

Tries to convert an `&OsStr` to a `&str`.

```rust
use std::ffi::OsStr;

let os_str = OsStr::new("foo");
let as_str = <&str>::try_from(os_str).unwrap();
assert_eq!(as_str, "foo");
```

Source: [`os_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ffi/os_str.rs#L1514).
