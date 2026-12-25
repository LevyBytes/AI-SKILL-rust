# `std::sync::BarrierWaitResult` struct

```rust
pub struct BarrierWaitResult(/* private fields */);
```

`std::sync::BarrierWaitResult`. Stable since 1.0.0.

A `BarrierWaitResult` is returned by [`Barrier::wait()`](barrier-struct/wait.md) when all threads
in the [`Barrier`](barrier-struct/barrier-struct.md) have rendezvoused.

## Examples

```rust
use std::sync::Barrier;

let barrier = Barrier::new(1);
let barrier_wait_result = barrier.wait();
```

## `is_leader`

```rust
#[must_use]
pub fn is_leader(&self) -> bool
```

`impl BarrierWaitResult`. Stable since 1.0.0.

Returns `true` if this thread is the "leader thread" for the call to
[`Barrier::wait()`](barrier-struct/wait.md).

Only one thread will have `true` returned from their result, all other
threads will have `false` returned.

### Examples

```rust
use std::sync::Barrier;

let barrier = Barrier::new(1);
let barrier_wait_result = barrier.wait();
println!("{:?}", barrier_wait_result.is_leader());
```

## Trait implementations

```rust
impl Debug for BarrierWaitResult
```

Source: [`barrier.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/barrier.rs#L56).
