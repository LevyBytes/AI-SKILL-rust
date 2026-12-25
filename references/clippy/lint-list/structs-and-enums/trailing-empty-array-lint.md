# `clippy::trailing_empty_array` (nursery)

Group: `clippy::nursery`. Default level: allow. Added in: 1.58.0.

Message: struct with a trailing zero-sized array but without `#[repr(C)]` or another `repr` attribute

## What it does

Displays a warning when a struct with a trailing zero-sized array is declared without a `repr` attribute.

## Why is this bad?

Zero-sized arrays aren't very useful in Rust itself, so such a struct is likely being created to pass to C code or in some other situation where control over memory layout matters (for example, in conjunction with manual allocation to make it easy to compute the offset of the array). Either way, `#[repr(C)]` (or another `repr` attribute) is needed.

## Example

```rust,no_run
struct RarelyUseful {
    some_field: u32,
    last: [u32; 0],
}
```

Use instead:

```rust,no_run
#[repr(C)]
struct MoreOftenUseful {
    some_field: usize,
    last: [u32; 0],
}
```

Source: [`trailing_empty_array.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/trailing_empty_array.rs#L8).
