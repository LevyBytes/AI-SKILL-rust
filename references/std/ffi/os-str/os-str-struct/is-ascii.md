# `OsStr`: `is_ascii`

```rust
#[must_use]
pub fn is_ascii(&self) -> bool
```

`impl OsStr`. Stable since 1.53.0.

Checks if all characters in this string are within the ASCII range.

An empty string returns `true`.

## Examples

```rust
use std::ffi::OsString;

let ascii = OsString::from("hello!\n");
let non_ascii = OsString::from("Grüße, Jürgen ❤");

assert!(ascii.is_ascii());
assert!(!non_ascii.is_ascii());
```

Source: [`os_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ffi/os_str.rs#L1288).
