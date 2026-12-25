# `clippy::uninit_assumed_init` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: 1.39.0.

Message: `MaybeUninit::uninit().assume_init()`

## What it does

Checks for `MaybeUninit::uninit().assume_init()`.

## Why is this bad?

For most types, this is undefined behavior.

## Known problems

For now, we accept empty tuples and tuples / arrays
of `MaybeUninit`. There may be other types that allow uninitialized
data, but those are not yet rigorously defined.

## Example

```rust,no_run
// Beware the UB
use std::mem::MaybeUninit;

let _: usize = unsafe { MaybeUninit::uninit().assume_init() };
```

Note that the following is OK:

```rust,no_run
use std::mem::MaybeUninit;

let _: [MaybeUninit<bool>; 5] = unsafe {
    MaybeUninit::uninit().assume_init()
};
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L4162).
