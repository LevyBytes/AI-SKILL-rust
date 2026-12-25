# `String`: appending with `push` and `push_str`

## `push_str`

```rust
pub fn push_str(&mut self, string: &str)
```

`impl String`. Stable since 1.0.0.

Appends a given string slice onto the end of this `String`.

### Panics

Panics if the new capacity exceeds `isize::MAX` _bytes_.

### Examples

```rust
let mut s = String::from("foo");

s.push_str("bar");

assert_eq!("foobar", s);
```

## `push`

```rust
pub fn push(&mut self, ch: char)
```

`impl String`. Stable since 1.0.0.

Appends the given [`char`](../../../../core/primitive-types/char-type/char-type.md) to the end of this `String`.

### Panics

Panics if the new capacity exceeds `isize::MAX` _bytes_.

### Examples

```rust
let mut s = String::from("abc");

s.push('1');
s.push('2');
s.push('3');

assert_eq!("abc123", s);
```

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L1126).
