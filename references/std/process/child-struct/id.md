# `Child`: `id`

```rust
#[must_use]
pub fn id(&self) -> u32
```

`impl Child`. Stable since 1.3.0.

Returns the OS-assigned process identifier associated with this child.

## Examples

```rust,no_run
use std::process::Command;

let mut command = Command::new("ls");
if let Ok(child) = command.spawn() {
    println!("Child's ID is {}", child.id());
} else {
    println!("ls command didn't start");
}
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs#L2369).
