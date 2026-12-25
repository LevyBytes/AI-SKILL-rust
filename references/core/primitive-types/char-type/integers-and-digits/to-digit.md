# `char`: `to_digit`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_digit(self, radix: u32) -> Option<u32>
```

`impl char`. Stable since 1.0.0; const since 1.67.0.

Converts a `char` to a digit in the given radix.

[What a radix is, with common values](is-digit.md).

'Digit' is defined to be only the following characters:

* `0-9`
* `a-z`
* `A-Z`

## Errors

Returns `None` if the `char` does not refer to a digit in the given radix.

## Panics

Panics if given a radix smaller than 2 or larger than 36.

## Examples

Basic usage:

```rust
assert_eq!('1'.to_digit(10), Some(1));
assert_eq!('f'.to_digit(16), Some(15));
```

Passing a non-digit results in failure:

```rust
assert_eq!('f'.to_digit(10), None);
assert_eq!('z'.to_digit(16), None);
```

Passing a large radix, causing a panic:

```rust,should_panic
// this panics
let _ = '1'.to_digit(37);
```

Passing a small radix, causing a panic:

```rust,should_panic
// this panics
let _ = '1'.to_digit(1);
```

Source: [`methods.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/methods.rs#L409).
