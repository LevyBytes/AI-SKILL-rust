# `String`: `truncate`

```rust
pub fn truncate(&mut self, new_len: usize)
```

`impl String`. Stable since 1.0.0.

Shortens this `String` to the specified length.

If `new_len` is greater than or equal to the string's current length, this has no
effect.

Note that this method has no effect on the allocated capacity
of the string

## Panics

Panics if `new_len` does not lie on a [`char`](../../../../core/primitive-types/char-type/char-type.md) boundary.

## Examples

```rust
let mut s = String::from("hello");

s.truncate(2);

assert_eq!("he", s);
```

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L1512).
