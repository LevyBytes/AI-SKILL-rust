# `Hasher`: `finish`

```rust
#[must_use]
fn finish(&self) -> u64
```

Required. Stable since 1.0.0.

Returns the hash value for the values written so far.

Despite its name, the method does not reset the hasher’s internal
state. Additional [`write`](write.md)s will continue from the current value.
If you need to start a fresh hash value, you will have to create
a new hasher.

## Examples

```rust
use std::hash::{DefaultHasher, Hasher};

let mut hasher = DefaultHasher::new();
hasher.write(b"Cool!");

println!("Hash is {:x}!", hasher.finish());
```

Source: [`hash`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/hash/mod.rs#L334).
