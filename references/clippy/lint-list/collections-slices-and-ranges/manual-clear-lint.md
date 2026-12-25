# `clippy::manual_clear` (perf)

Group: `clippy::perf`. Default level: warn. Added in: 1.97.0.

Message: using `truncate(0)` instead of `clear()`

## What it does

Checks for `.truncate(0)` calls on standard library types where it can be replaced with `.clear()`.

Currently this includes `Vec`, `VecDeque`, `String`, and `OsString`.

## Why is this bad?

`clear()` expresses the intent better and is likely to be more efficient than `truncate(0)`.

## Example

```rust,no_run
let mut v = vec![1, 2, 3];
v.truncate(0);
```

Use instead:

```rust,no_run
let mut v = vec![1, 2, 3];
v.clear();
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L1802).
