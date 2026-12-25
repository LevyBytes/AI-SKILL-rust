# `clippy::transmute_null_to_fn` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: 1.68.0.

Message: transmute results in a null function pointer, which is undefined behavior

## What it does

Checks for null function pointer creation through transmute.

## Why is this bad?

Creating a null function pointer is undefined behavior.

More info: https://doc.rust-lang.org/nomicon/ffi.html#the-nullable-pointer-optimization

## Known problems

Not all cases can be detected at the moment of this writing.
For example, variables which hold a null pointer and are then fed to a `transmute`
call, aren't detectable yet.

## Example

```rust,no_run
let null_fn: fn() = unsafe { std::mem::transmute( std::ptr::null::<()>() ) };
```

Use instead:

```rust,no_run
let null_fn: Option<fn()> = None;
```

Source: [`transmute/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/transmute/mod.rs#L237).
