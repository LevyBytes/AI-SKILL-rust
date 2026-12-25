# `str`: `split_at` and `split_at_mut`

## `split_at`

```rust
#[must_use]
pub const fn split_at(&self, mid: usize) -> (&str, &str)
```

`impl str`. Stable since 1.4.0; const since 1.86.0.

Divides one string slice into two at a byte offset.

The argument, `mid`, should be a byte offset from the start of the
string. It must also be on the boundary of a UTF-8 code point.

The first returned slice contains exactly the first `mid` bytes, and the
second contains all remaining bytes.

To get mutable string slices instead, see the [`split_at_mut`](#split_at_mut)
method.

### Panics

Panics if `mid` is not on a UTF-8 code point boundary, or if it is past
the end of the last code point of the string slice.  For a non-panicking
alternative see [`split_at_checked`](split-at-checked-and-split-at-mut-checked.md#split_at_checked).

### Examples

```rust
let s = "Per Martin-Löf";

let (first, last) = s.split_at(3);

assert_eq!("Per", first);
assert_eq!(" Martin-Löf", last);
```

## `split_at_mut`

```rust
#[must_use]
pub const fn split_at_mut(&mut self, mid: usize) -> (&mut str, &mut str)
```

`impl str`. Stable since 1.4.0; const since 1.86.0.

Divides one mutable string slice into two at a byte offset.

The argument, `mid`, should be a byte offset from the start of the
string. It must also be on the boundary of a UTF-8 code point.

The first returned slice contains exactly the first `mid` bytes, and the
second contains all remaining bytes.

To get immutable string slices instead, see the [`split_at`](#split_at) method.

### Panics

Panics if `mid` is not on a UTF-8 code point boundary, or if it is past
the end of the last code point of the string slice.  For a non-panicking
alternative see [`split_at_mut_checked`](split-at-checked-and-split-at-mut-checked.md#split_at_mut_checked).

### Examples

```rust
let mut s = "Per Martin-Löf".to_string();
{
    let (first, last) = s.split_at_mut(3);
    first.make_ascii_uppercase();
    assert_eq!("PER", first);
    assert_eq!(" Martin-Löf", last);
}
assert_eq!("PER Martin-Löf", s);
```

Source: [`str`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/mod.rs#L859).
