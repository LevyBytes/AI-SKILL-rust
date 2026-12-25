# `clippy::cloned_ref_to_slice_refs` (perf)

Group: `clippy::perf`. Default level: warn. Added in: 1.89.0.

Message: cloning a reference for slice references

## What it does

Checks for slice references with cloned references such as `&[f.clone()]`.

## Why is this bad

A reference does not need to be owned in order to be used as a slice.

## Known problems

This lint does not know whether or not a clone implementation has side effects.

## Example

```rust,ignore
let data = 10;
let data_ref = &data;
take_slice(&[data_ref.clone()]);
```

Use instead:

```rust,ignore
use std::slice;
let data = 10;
let data_ref = &data;
take_slice(slice::from_ref(data_ref));
```

Source: [`cloned_ref_to_slice_refs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/cloned_ref_to_slice_refs.rs#L21).
