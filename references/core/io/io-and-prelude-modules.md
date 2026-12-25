# `core::io` and `core::io::prelude` modules

## `core::io` module

Module `core::io`. Nightly-only: `core_io`.

Traits, helpers, and type definitions for core I/O functionality.

## `core::io::prelude` module

Module `core::io::prelude`. Nightly-only: `core_io`.

The I/O Prelude.

[Purpose of the prelude: one glob import for I/O traits](../../std/io/prelude-module.md).

```rust
# #![feature(core_io)]
# #![allow(unused_imports)]
use core::io::prelude::*;
```

Source: [`io`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/mod.rs), [`prelude.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/prelude.rs).
