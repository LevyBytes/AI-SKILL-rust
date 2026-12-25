# `std::env`: `Vars` and `VarsOs` structs

## `Vars` struct

```rust
pub struct Vars { /* private fields */ }
```

`std::env::Vars`. Stable since 1.0.0.

An iterator over a snapshot of the environment variables of this process.

This structure is created by [`env::vars()`](vars-and-vars-os.md#vars). See its documentation for more.

### Trait implementations

```rust
impl Iterator for Vars
impl Debug for Vars
```

## `VarsOs` struct

```rust
pub struct VarsOs { /* private fields */ }
```

`std::env::VarsOs`. Stable since 1.0.0.

An iterator over a snapshot of the environment variables of this process.

This structure is created by [`env::vars_os()`](vars-and-vars-os.md#vars_os). See its documentation for more.

### Trait implementations

```rust
impl !Send for VarsOs
impl !Sync for VarsOs
impl Iterator for VarsOs
impl Debug for VarsOs
```

Source: [`env.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/env.rs#L90).
