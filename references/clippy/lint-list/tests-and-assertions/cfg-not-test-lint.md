# `clippy::cfg_not_test` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.81.0.

Message: enforce against excluding code from test builds

## What it does

Checks for usage of `cfg` that excludes code from `test` builds. (i.e., `#[cfg(not(test))]`)

## Why is this bad?

This may give the false impression that a codebase has 100% coverage, yet actually has untested code.
Enabling this also guards against excessive mockery as well, which is an anti-pattern.

## Example

```rust
# fn important_check() {}
#[cfg(not(test))]
important_check(); // I'm not actually tested, but not including me will falsely increase coverage!
```

Use instead:

```rust
# fn important_check() {}
important_check();
```

Source: [`cfg_not_test.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/cfg_not_test.rs#L7).
