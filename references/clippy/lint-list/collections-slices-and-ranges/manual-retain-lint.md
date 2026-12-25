# `clippy::manual_retain` (perf)

Group: `clippy::perf`. Default level: warn. Added in: 1.64.0.

Message: `retain()` is simpler and the same functionalities

## What it does

Checks for code to be replaced by `.retain()`.

## Why is this bad?

`.retain()` is simpler and avoids needless allocation.

## Example

```rust,no_run
let mut vec = vec![0, 1, 2];
vec = vec.iter().filter(|&x| x % 2 == 0).copied().collect();
vec = vec.into_iter().filter(|x| x % 2 == 0).collect();
```

Use instead:

```rust,no_run
let mut vec = vec![0, 1, 2];
vec.retain(|x| x % 2 == 0);
vec.retain(|x| x % 2 == 0);
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`manual_retain.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/manual_retain.rs#L24).
