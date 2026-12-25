# `clippy::manual_memcpy` (perf)

Group: `clippy::perf`. Default level: warn. Added in: pre 1.29.0.

Message: manually copying items between slices

## What it does

Checks for for-loops that manually copy items between
slices that could be optimized by having a memcpy.

## Why is this bad?

It is not as fast as a memcpy.

## Example

```rust,no_run
# let src = vec![1];
# let mut dst = vec![0; 65];
for i in 0..src.len() {
    dst[i + 64] = src[i];
}
```

Use instead:

```rust,no_run
# let src = vec![1];
# let mut dst = vec![0; 65];
dst[64..(src.len() + 64)].clone_from_slice(&src[..]);
```

Source: [`loops/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/loops/mod.rs#L397).
