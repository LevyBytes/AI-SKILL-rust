# `clippy::transmute_ptr_to_ptr` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: pre 1.29.0.

Message: transmutes from a pointer to a pointer / a reference to a reference

## What it does

Checks for transmutes from a pointer to a pointer, or
from a reference to a reference.

## Why is this bad?

Transmutes are dangerous, and these can instead be
written as casts.

## Example

```rust,no_run
let ptr = &1u32 as *const u32;
unsafe {
    // pointer-to-pointer transmute
    let _: *const f32 = std::mem::transmute(ptr);
    // ref-ref transmute
    let _: &f32 = std::mem::transmute(&1u32);
}
// These can be respectively written:
let _ = ptr as *const f32;
let _ = unsafe{ &*(&1u32 as *const u32 as *const f32) };
```

Source: [`transmute/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/transmute/mod.rs#L265).
