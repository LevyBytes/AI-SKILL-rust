# `Pin`: `set`

```rust
pub fn set(&mut self, value: Ptr::Target)
where
    Ptr::Target: Sized,
```

`impl<Ptr: DerefMut> Pin<Ptr>`. Stable since 1.33.0.

Assigns a new value to the memory location pointed to by the `Pin<Ptr>`.

This overwrites pinned data, but that is okay: the original pinned value's destructor gets
run before being overwritten and the new value is also a valid value of the same type, so
no pinning invariant is violated. See [the `pin` module documentation](../the-drop-guarantee.md#subtle-details-and-the-drop-guarantee)
for more information on how this upholds the pinning invariants.

## Example

```rust
use std::pin::Pin;

let mut val: u8 = 5;
let mut pinned: Pin<&mut u8> = Pin::new(&mut val);
println!("{}", pinned); // 5
pinned.set(10);
println!("{}", pinned); // 10
```

Source: [`pin.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/pin.rs#L1485).
