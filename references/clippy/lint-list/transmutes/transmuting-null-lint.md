# `clippy::transmuting_null` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: 1.35.0.

Message: transmutes from a null pointer to a reference, which is undefined behavior

## What it does

Checks for transmute calls which would receive a null pointer.

## Why is this bad?

Transmuting a null pointer is undefined behavior.

## Known problems

Not all cases can be detected at the moment of this writing.
For example, variables which hold a null pointer and are then fed to a `transmute`
call, aren't detectable yet.

## Example

```rust,no_run
let null_ref: &u64 = unsafe { std::mem::transmute(0 as *const u64) };
```

Source: [`transmute/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/transmute/mod.rs#L375).
