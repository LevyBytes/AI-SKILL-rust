# `std::process::id` function

```rust
#[must_use]
pub fn id() -> u32
```

`std::process::id`. Stable since 1.26.0.

Returns the OS-assigned process identifier associated with this process.

## Examples

```rust,no_run
use std::process;

println!("My pid is {}", process::id());
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs#L2657).
