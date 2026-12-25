# `Hasher`: `write`

```rust
fn write(&mut self, bytes: &[u8])
```

Required. Stable since 1.0.0.

Writes some data into this `Hasher`.

## Examples

```rust
use std::hash::{DefaultHasher, Hasher};

let mut hasher = DefaultHasher::new();
let data = [0x01, 0x23, 0x45, 0x67, 0x89, 0xab, 0xcd, 0xef];

hasher.write(&data);

println!("Hash is {:x}!", hasher.finish());
```

## Note to Implementers

You generally should not do length-prefixing as part of implementing
this method.  It's up to the [`Hash`](../hash-trait/hash-trait.md) implementation to call
[`Hasher::write_length_prefix`](write-length-prefix.md) before sequences that need it.

Source: [`hash`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/hash/mod.rs#L357).
