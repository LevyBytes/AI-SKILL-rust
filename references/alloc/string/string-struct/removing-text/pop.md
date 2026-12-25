# `String`: `pop`

```rust
pub fn pop(&mut self) -> Option<char>
```

`impl String`. Stable since 1.0.0.

Removes the last character from the string buffer and returns it.

Returns [`None`](../../../../core/option/option-enum/option-enum.md) if this `String` is empty.

## Examples

```rust
let mut s = String::from("abč");

assert_eq!(s.pop(), Some('č'));
assert_eq!(s.pop(), Some('b'));
assert_eq!(s.pop(), Some('a'));

assert_eq!(s.pop(), None);
```

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L1536).
