# `Vec`: slices of a vector with `&v`

## Slicing

A `Vec` can be mutable. On the other hand, slices are read-only objects.
To get a [slice](../../../core/primitive-types/slice-type/slice-type.md), use [`&`](../../../core/primitive-types/reference-type/reference-type.md). Example:

```rust
fn read_slice(slice: &[usize]) {
    // ...
}

let v = vec![0, 1];
read_slice(&v);

// ... and that's all!
// you can also do it like this:
let u: &[usize] = &v;
// or like this:
let u: &[_] = &v;
```

In Rust, it's more common to pass slices as arguments rather than vectors
when you just want to provide read access. The same goes for [`String`](../../string/string-struct/string-struct.md) and
[`&str`](../../../core/primitive-types/str-type/str-type.md).

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L442).
