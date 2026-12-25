# `boxed_slice_into_iter` lint (warn by default)

The `boxed_slice_into_iter` lint detects calling `into_iter` on boxed slices.

## Example

```rust,edition2021
# #![allow(unused)]
vec![1, 2, 3].into_boxed_slice().into_iter().for_each(|n| { *n; });
```

This will produce:

```text
warning: this method call resolves to `<&Box<[T]> as IntoIterator>::into_iter` (due to backwards compatibility), but will resolve to `<Box<[T]> as IntoIterator>::into_iter` in Rust 2024
 --> lint_example.rs:3:34
  |
3 | vec![1, 2, 3].into_boxed_slice().into_iter().for_each(|n| { *n; });
  |                                  ^^^^^^^^^
  |
  = warning: this changes meaning in Rust 2024
  = note: for more information, see <https://doc.rust-lang.org/edition-guide/rust-2024/intoiterator-box-slice.html>
  = note: `#[warn(boxed_slice_into_iter)]` (part of `#[warn(rust_2024_compatibility)]`) on by default
help: use `.iter()` instead of `.into_iter()` to avoid ambiguity
  |
3 - vec![1, 2, 3].into_boxed_slice().into_iter().for_each(|n| { *n; });
3 + vec![1, 2, 3].into_boxed_slice().iter().for_each(|n| { *n; });
  |
help: or use `IntoIterator::into_iter(..)` instead of `.into_iter()` to explicitly iterate by value
  |
3 - vec![1, 2, 3].into_boxed_slice().into_iter().for_each(|n| { *n; });
3 + IntoIterator::into_iter(vec![1, 2, 3].into_boxed_slice()).for_each(|n| { *n; });
  |
```

## Explanation

Since Rust 1.80.0, boxed slices implement `IntoIterator`. However, to avoid
breakage, `boxed_slice.into_iter()` in Rust 2015, 2018, and 2021 code will still
behave as `(&boxed_slice).into_iter()`, returning an iterator over
references, just like in Rust 1.79.0 and earlier.
This only applies to the method call syntax `boxed_slice.into_iter()`, not to
any other syntax such as `for _ in boxed_slice` or `IntoIterator::into_iter(boxed_slice)`.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#boxed-slice-into-iter).
