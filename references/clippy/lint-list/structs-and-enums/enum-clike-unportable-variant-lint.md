# `clippy::enum_clike_unportable_variant` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: pre 1.29.0.

Message: C-like enums that are `repr(isize/usize)` and have values that don't fit into an `i32`

## What it does

Checks for C-like enumerations that are
`repr(isize/usize)` and have values that don't fit into an `i32`.

## Why is this bad?

This will truncate the variant value on 32 bit
architectures, but works fine on 64 bit.

## Example

```rust,no_run
# #[cfg(target_pointer_width = "64")]
#[repr(usize)]
enum NonPortable {
    X = 0x1_0000_0000,
    Y = 0,
}
```

Source: [`enum_clike.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/enum_clike.rs#L8).
