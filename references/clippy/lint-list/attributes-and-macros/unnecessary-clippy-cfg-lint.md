# `clippy::unnecessary_clippy_cfg` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.78.0.

Message: usage of `cfg_attr(clippy, allow(clippy::lint))` instead of `allow(clippy::lint)`

## What it does

Checks for `#[cfg_attr(clippy, allow(clippy::lint))]`
and suggests to replace it with `#[allow(clippy::lint)]`.

## Why is this bad?

There is no reason to put clippy attributes behind a clippy `cfg` as they are not
run by anything else than clippy.

## Example

```rust,no_run
#![cfg_attr(clippy, allow(clippy::deprecated_cfg_attr))]
```

Use instead:

```rust,no_run
#![allow(clippy::deprecated_cfg_attr)]
```

Source: [`attrs/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/attrs/mod.rs#L404).
