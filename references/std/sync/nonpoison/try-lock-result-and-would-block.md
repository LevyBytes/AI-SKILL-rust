# `nonpoison::TryLockResult` and `WouldBlock`

## `TryLockResult` type alias

```rust
pub type TryLockResult<Guard> = Result<Guard, WouldBlock>;
```

`std::sync::nonpoison::TryLockResult`. Nightly-only: `sync_nonpoison`.

A type alias for the result of a nonblocking locking method.

## `WouldBlock` struct

```rust
pub struct WouldBlock;
```

`std::sync::nonpoison::WouldBlock`. Nightly-only: `sync_nonpoison`.

A lock could not be acquired at this time because the operation would otherwise block.

### Trait implementations

```rust
impl Debug for WouldBlock
impl Display for WouldBlock
```

Source: [`nonpoison.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/nonpoison.rs#L12).
