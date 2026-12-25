# `str`: `trim`

```rust
#[must_use = "this returns the trimmed string as a slice, without modifying the original"]
pub fn trim(&self) -> &str
```

`impl str`. Stable since 1.0.0.

Returns a string slice with leading and trailing whitespace removed.

'Whitespace' is defined according to the terms of the Unicode Derived
Core Property `White_Space`, which includes newlines.

## Examples

```rust
let s = "\n Hello\tworld\t\n";

assert_eq!("Hello\tworld", s.trim());
```

Source: [`str`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/mod.rs#L2185).
