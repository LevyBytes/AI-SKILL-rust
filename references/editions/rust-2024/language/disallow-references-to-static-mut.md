# Disallow references to `static mut`: the `static_mut_refs` lint

## Summary

- The [`static_mut_refs`](../../../compiler/lint-list/editions/static-mut-refs-lint.md) lint level is now `deny` by default.
  This checks for taking a shared or mutable reference to a `static mut`.

## Details

The [`static_mut_refs`](../../../compiler/lint-list/editions/static-mut-refs-lint.md) lint detects taking a reference to a [`static mut`](../../../language/items/static-items/mutable-statics.md). In the 2024 Edition, this lint is now `deny` by default to emphasize that you should avoid making these references.

```rust
static mut X: i32 = 23;
static mut Y: i32 = 24;

unsafe {
    let y = &X;             // ERROR: shared reference to mutable static
    let ref x = X;          // ERROR: shared reference to mutable static
    let (x, y) = (&X, &Y);  // ERROR: shared reference to mutable static
}
```

Merely taking such a reference in violation of Rust's mutability XOR aliasing requirement has always been *instantaneous* [undefined behavior](../../../language/unsafety/behavior-considered-undefined.md), **even if the reference is never read from or written to**.  Furthermore, upholding mutability XOR aliasing for a `static mut` requires *reasoning about your code globally*, which can be particularly difficult in the face of reentrancy and/or multithreading.

Note that there are some cases where implicit references are automatically created without a visible `&` operator. For example, these situations will also trigger the lint:

```rust
static mut NUMS: &[u8; 3] = &[0, 1, 2];

unsafe {
    println!("{NUMS:?}");   // ERROR: shared reference to mutable static
    let n = NUMS.len();     // ERROR: shared reference to mutable static
}
```

## Migration

There is no automatic migration to fix these references to `static mut`. To avoid undefined behavior you must rewrite your code to use a different approach as recommended in the [Alternatives](static-mut-replaced-by-atomics-and-locks.md#alternatives) section.

Source: [`static-mut-references`](https://doc.rust-lang.org/1.100.1/edition-guide/rust-2024/static-mut-references.html).
