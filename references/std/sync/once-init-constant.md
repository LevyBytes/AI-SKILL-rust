# `std::sync::ONCE_INIT` constant

```rust
pub const ONCE_INIT: Once;
```

`std::sync::ONCE_INIT`. Stable since 1.0.0. Deprecated since 1.38.0: the `Once::new()` function is now preferred.

Initialization value for static [`Once`](once-struct/once-struct.md) values.

## Examples

```rust
use std::sync::{Once, ONCE_INIT};

static START: Once = ONCE_INIT;
```

Source: [`once.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/once.rs#L76).
