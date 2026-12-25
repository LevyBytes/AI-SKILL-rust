# `char`: `Pattern` for searching strings

```rust
impl Pattern for char
```

Nightly-only: `pattern`.

Searches for chars that are equal to a given [`char`](char-type.md).

## Examples

```rust
assert_eq!("Hello world".find('o'), Some(4));
```

Source: [`pattern.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/pattern.rs#L562).
