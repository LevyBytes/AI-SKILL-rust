# `String`: `remove`

```rust
pub fn remove(&mut self, idx: usize) -> char
```

`impl String`. Stable since 1.0.0.

Removes a [`char`](../../../../core/primitive-types/char-type/char-type.md) from this `String` at byte position `idx` and returns it.

Copies all bytes after the removed char to new positions.

Note that calling this in a loop can result in quadratic behavior.

## Panics

Panics if `idx` is larger than or equal to the `String`'s length,
or if it does not lie on a [`char`](../../../../core/primitive-types/char-type/char-type.md) boundary.

## Examples

```rust
let mut s = String::from("abç");

assert_eq!(s.remove(0), 'a');
assert_eq!(s.remove(1), 'ç');
assert_eq!(s.remove(0), 'b');
```

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L1570).
