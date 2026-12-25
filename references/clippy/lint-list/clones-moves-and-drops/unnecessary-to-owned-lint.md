# `clippy::unnecessary_to_owned` (perf)

Group: `clippy::perf`. Default level: warn. Added in: 1.59.0.

Message: unnecessary calls to `to_owned`-like functions

## What it does

Checks for unnecessary calls to [`ToOwned::to_owned`](../../../alloc/borrow-module-and-to-owned.md#to_owned)
and other `to_owned`-like functions.

## Why is this bad?

The unnecessary calls result in useless allocations.

## Known problems

`unnecessary_to_owned` can falsely trigger if `IntoIterator::into_iter` is applied to an
owned copy of a resource and the resource is later used mutably. See
[#8148](https://github.com/rust-lang/rust-clippy/issues/8148).

## Example

```rust,no_run
let path = std::path::Path::new("x");
foo(&path.to_string_lossy().to_string());
fn foo(s: &str) {}
```

Use instead:

```rust,no_run
let path = std::path::Path::new("x");
foo(&path.to_string_lossy());
fn foo(s: &str) {}
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L4654).
