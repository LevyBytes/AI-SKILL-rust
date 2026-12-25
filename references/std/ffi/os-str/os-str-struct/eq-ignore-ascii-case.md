# `OsStr`: `eq_ignore_ascii_case`

```rust
pub fn eq_ignore_ascii_case<S: AsRef<OsStr>>(&self, other: S) -> bool
```

`impl OsStr`. Stable since 1.53.0.

Checks that two strings are an ASCII case-insensitive match.

Same as `to_ascii_lowercase(a) == to_ascii_lowercase(b)`,
but without allocating and copying temporaries.

## Examples

```rust
use std::ffi::OsString;

assert!(OsString::from("Ferris").eq_ignore_ascii_case("FERRIS"));
assert!(OsString::from("Ferrös").eq_ignore_ascii_case("FERRöS"));
assert!(!OsString::from("Ferrös").eq_ignore_ascii_case("FERRÖS"));
```

Source: [`os_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ffi/os_str.rs#L1307).
