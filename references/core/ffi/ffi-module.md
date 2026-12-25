# `core::ffi` module

Module `core::ffi`. Stable since 1.30.0.

Platform-specific types, as defined by C.

Code that interacts via FFI will almost certainly be using the
base types provided by C, which aren't nearly as nicely defined
as Rust's primitive types. This module provides types which will
match those defined by C, so that code that interacts with C will
refer to the correct types.

Source: [`ffi`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ffi/mod.rs).
