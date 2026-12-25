# `clippy::mem_replace_with_uninit` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: 1.39.0.

Message: `mem::replace(&mut _, mem::uninitialized())` or `mem::replace(&mut _, mem::zeroed())`

## What it does

Checks for `mem::replace(&mut _, mem::uninitialized())`
and `mem::replace(&mut _, mem::zeroed())`.

## Why is this bad?

This will lead to undefined behavior even if the
value is overwritten later, because the uninitialized value may be
observed in the case of a panic.

## Example

```rust,no_run
use std::mem;
# fn may_panic(v: Vec<i32>) -> Vec<i32> { v }

#[allow(deprecated, invalid_value)]
fn myfunc (v: &mut Vec<i32>) {
    let taken_v = unsafe { mem::replace(v, mem::uninitialized()) };
    let new_v = may_panic(taken_v); // undefined behavior on panic
    mem::forget(mem::replace(v, new_v));
}
```

The [take_mut](https://docs.rs/take_mut) crate offers a sound solution,
at the cost of either lazily creating a replacement value or aborting
on panic, to ensure that the uninitialized value cannot be observed.

Source: [`mem_replace.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/mem_replace.rs#L94).
