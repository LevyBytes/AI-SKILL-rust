# `array_into_iter` lint (warn by default)

The `array_into_iter` lint detects calling `into_iter` on arrays.

## Example

```rust,edition2018
# #![allow(unused)]
[1, 2, 3].into_iter().for_each(|n| { *n; });
```

This will produce:

```text
warning: this method call resolves to `<&[T; N] as IntoIterator>::into_iter` (due to backwards compatibility), but will resolve to `<[T; N] as IntoIterator>::into_iter` in Rust 2021
 --> lint_example.rs:3:11
  |
3 | [1, 2, 3].into_iter().for_each(|n| { *n; });
  |           ^^^^^^^^^
  |
  = warning: this changes meaning in Rust 2021
  = note: for more information, see <https://doc.rust-lang.org/edition-guide/rust-2021/IntoIterator-for-arrays.html>
  = note: `#[warn(array_into_iter)]` (part of `#[warn(rust_2021_compatibility)]`) on by default
help: use `.iter()` instead of `.into_iter()` to avoid ambiguity
  |
3 - [1, 2, 3].into_iter().for_each(|n| { *n; });
3 + [1, 2, 3].iter().for_each(|n| { *n; });
  |
help: or use `IntoIterator::into_iter(..)` instead of `.into_iter()` to explicitly iterate by value
  |
3 - [1, 2, 3].into_iter().for_each(|n| { *n; });
3 + IntoIterator::into_iter([1, 2, 3]).for_each(|n| { *n; });
  |
```

## Explanation

Since Rust 1.53, arrays implement `IntoIterator`. However, to avoid
breakage, `array.into_iter()` in Rust 2015 and 2018 code will still
behave as `(&array).into_iter()`, returning an iterator over
references, just like in Rust 1.52 and earlier.
This only applies to the method call syntax `array.into_iter()`, not to
any other syntax such as `for _ in array` or `IntoIterator::into_iter(array)`.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#array-into-iter).
