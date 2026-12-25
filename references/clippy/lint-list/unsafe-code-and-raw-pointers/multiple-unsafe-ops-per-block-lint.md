# `clippy::multiple_unsafe_ops_per_block` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.69.0.

Message: more than one unsafe operation per `unsafe` block

## What it does

Checks for `unsafe` blocks that contain more than one unsafe operation.

## Why restrict this?

Combined with `undocumented_unsafe_blocks`,
this lint ensures that each unsafe operation must be independently justified.
Combined with `unused_unsafe`, this lint also ensures
elimination of unnecessary unsafe blocks through refactoring.

## Example

```rust,no_run
/// Reads a `char` from the given pointer.
///
/// # Safety
///
/// `ptr` must point to four consecutive, initialized bytes which
/// form a valid `char` when interpreted in the native byte order.
fn read_char(ptr: *const u8) -> char {
    // SAFETY: The caller has guaranteed that the value pointed
    // to by `bytes` is a valid `char`.
    unsafe { char::from_u32_unchecked(*ptr.cast::<u32>()) }
}
```

Use instead:

```rust,no_run
/// Reads a `char` from the given pointer.
///
/// # Safety
///
/// - `ptr` must be 4-byte aligned, point to four consecutive
///   initialized bytes, and be valid for reads of 4 bytes.
/// - The bytes pointed to by `ptr` must represent a valid
///   `char` when interpreted in the native byte order.
fn read_char(ptr: *const u8) -> char {
    // SAFETY: `ptr` is 4-byte aligned, points to four consecutive
    // initialized bytes, and is valid for reads of 4 bytes.
    let int_value = unsafe { *ptr.cast::<u32>() };

    // SAFETY: The caller has guaranteed that the four bytes
    // pointed to by `bytes` represent a valid `char`.
    unsafe { char::from_u32_unchecked(int_value) }
}
```

## Notes

- Unsafe operations only count towards the total for the innermost
  enclosing `unsafe` block.
- Each call to a macro expanding to unsafe operations count for one
  unsafe operation.
- Taking a raw pointer to a union field is always safe and will
  not be considered unsafe by this lint, even when linting code written
  with a specified Rust version of 1.91 or earlier (which required
  using an `unsafe` block).

Source: [`multiple_unsafe_ops_per_block.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/multiple_unsafe_ops_per_block.rs#L14).
