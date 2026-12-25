# `missing_copy_implementations` lint (allowed by default)

The `missing_copy_implementations` lint detects potentially-forgotten
implementations of [`Copy`](../../../core/marker/copy-trait/copy-trait.md) for public types.

## Example

```rust,compile_fail
#![deny(missing_copy_implementations)]
pub struct Foo {
    pub field: i32
}
# fn main() {}
```

This will produce:

```text
error: type could implement `Copy`; consider adding `impl Copy`
 --> lint_example.rs:2:1
  |
2 | / pub struct Foo {
3 | |     pub field: i32
4 | | }
  | |_^
  |
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![deny(missing_copy_implementations)]
  |         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```

## Explanation

Historically (before 1.0), types were automatically marked as `Copy`
if possible. This was changed so that it required an explicit opt-in
by implementing the `Copy` trait. As part of this change, a lint was
added to alert if a copyable type was not marked `Copy`.

This lint is "allow" by default because this code isn't bad; it is
common to write newtypes like this specifically so that a `Copy` type
is no longer `Copy`. `Copy` types can result in unintended copies of
large data which can impact performance.

Source: [`allowed-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/allowed-by-default.html#missing-copy-implementations).
