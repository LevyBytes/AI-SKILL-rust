# `str`: `copy_from_str`

```rust
pub fn copy_from_str(&mut self, src: &str)
```

`impl str`. Nightly-only: `str_copy_from_str`.

Copies the string from `src` into `self`, using a memcpy.

The length of `src` must be the same as `self`.

## Panics

This function will panic if the two strings have different lengths.

## Examples

```rust
#![feature(str_copy_from_str)]
let src = "Saludos";
let mut dst = String::from("Grüße, Jürgen");

// Because the strings have to be the same length,
// we slice the destination slice from sixteen bytes
// to seven. It will panic if we don't do this.
dst[..7].copy_from_str(src);

assert_eq!(src, "Saludos");
assert_eq!(dst, "Saludos, Jürgen");
```

Rust enforces that there can only be one mutable reference with no
immutable references to a particular piece of data in a particular
scope. Because of this, attempting to use `copy_from_str` on a
single string will result in a compile failure:

```rust,compile_fail
#![feature(str_copy_from_str)]
let mut string = String::from("Abcde");

string[..2].copy_from_str(&string[3..]); // compile fail!
```

To work around this, we can use [`split_at_mut`](slicing/split-at-and-split-at-mut.md#split_at_mut) to create two distinct
sub-slices from a string:

```rust
#![feature(str_copy_from_str)]
let mut string = String::from("Abcde");

{
    let (left, right) = string.split_at_mut(2);
    left.copy_from_str(&right[1..]);
}

assert_eq!(string, "decde");
```

Source: [`str`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/mod.rs#L3023).
