# `clippy::unused_result_ok` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.82.0.

Message: Use of `.ok()` to silence `Result`'s `#[must_use]` is misleading. Use `let _ =` instead.

## What it does

Checks for calls to `Result::ok()` without using the returned `Option`.

## Why is this bad?

Using `Result::ok()` may look like the result is checked like `unwrap` or `expect` would do
but it only silences the warning caused by `#[must_use]` on the `Result`.

## Example

```rust,no_run
# fn some_function() -> Result<(), ()> { Ok(()) }
some_function().ok();
```

Use instead:

```rust,no_run
# fn some_function() -> Result<(), ()> { Ok(()) }
let _ = some_function();
```

Source: [`unused_result_ok.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/unused_result_ok.rs#L9).
