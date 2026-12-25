# `OsStr`: `new` and the empty default

## `new`

```rust
pub fn new<S: AsRef<OsStr> + ?Sized>(s: &S) -> &OsStr
```

`impl OsStr`. Stable since 1.0.0; const is nightly-only: `const_convert`.

Coerces into an `OsStr` slice.

### Examples

```rust
use std::ffi::OsStr;

let os_str = OsStr::new("foo");
```

## `Default` for `&OsStr`

```rust
impl Default for &OsStr {
    fn default() -> Self;
}
```

Stable since 1.9.0.

Creates an empty `OsStr`.

Source: [`os_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ffi/os_str.rs#L831).
