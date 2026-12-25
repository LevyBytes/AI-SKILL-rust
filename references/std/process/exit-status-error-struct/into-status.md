# `ExitStatusError`: `into_status`

```rust
#[must_use]
pub fn into_status(&self) -> ExitStatus
```

`impl ExitStatusError`. Nightly-only: `exit_status_error`.

Converts an `ExitStatusError` (back) to an `ExitStatus`.

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs#L2135).
