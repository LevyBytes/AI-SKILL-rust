# `String`: inserting with `insert` and `insert_str`

## `insert`

```rust
pub fn insert(&mut self, idx: usize, ch: char)
```

`impl String`. Stable since 1.0.0.

Inserts a character into this `String` at byte position `idx`.

Reallocates if `self.capacity()` is insufficient, which may involve copying all
`self.capacity()` bytes. Makes space for the insertion by copying all bytes of
`&self[idx..]` to new positions.

Note that calling this in a loop can result in quadratic behavior.

### Panics

Panics if `idx` is larger than the `String`'s length, or if it does not
lie on a [`char`](../../../../core/primitive-types/char-type/char-type.md) boundary.

### Examples

```rust
let mut s = String::with_capacity(3);

s.insert(0, 'f');
s.insert(1, 'o');
s.insert(2, 'o');

assert_eq!("foo", s);
```

## `insert_str`

```rust
pub fn insert_str(&mut self, idx: usize, string: &str)
```

`impl String`. Stable since 1.16.0.

Inserts a string slice into this `String` at byte position `idx`.

Reallocates if `self.capacity()` is insufficient, which may involve copying all
`self.capacity()` bytes. Makes space for the insertion by copying all bytes of
`&self[idx..]` to new positions.

Note that calling this in a loop can result in quadratic behavior.

### Panics

Panics if `idx` is larger than the `String`'s length, or if it does not
lie on a [`char`](../../../../core/primitive-types/char-type/char-type.md) boundary.

### Examples

```rust
let mut s = String::from("bar");

s.insert_str(0, "foo");

assert_eq!("foobar", s);
```

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L1772).
