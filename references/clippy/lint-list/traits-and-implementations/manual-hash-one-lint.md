# `clippy::manual_hash_one` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.75.0.

Message: manual implementations of `BuildHasher::hash_one`

## What it does

Checks for cases where [`BuildHasher::hash_one`](../../../core/hash/build-hasher-trait/hash-one.md) can be used.

## Why is this bad?

It is more concise to use the `hash_one` method.

## Example

```rust,no_run
use std::hash::{BuildHasher, Hash, Hasher};
use std::collections::hash_map::RandomState;

let s = RandomState::new();
let value = vec![1, 2, 3];

let mut hasher = s.build_hasher();
value.hash(&mut hasher);
let hash = hasher.finish();
```

Use instead:

```rust,no_run
use std::hash::BuildHasher;
use std::collections::hash_map::RandomState;

let s = RandomState::new();
let value = vec![1, 2, 3];

let hash = s.hash_one(&value);
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`manual_hash_one.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/manual_hash_one.rs#L12).
