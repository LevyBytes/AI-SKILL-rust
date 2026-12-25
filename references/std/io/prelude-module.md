# `std::io::prelude` module

Module `std::io::prelude`. Stable since 1.0.0.

The I/O Prelude.

The purpose of this module is to alleviate imports of many common I/O traits
by adding a glob import to the top of I/O heavy modules:

```rust
# #![allow(unused_imports)]
use std::io::prelude::*;
```

Source: [`prelude.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/io/prelude.rs).
