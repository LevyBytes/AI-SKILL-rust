# `std::process`: `CommandEnvs` and `CommandResolvedEnvs` structs

## `CommandEnvs` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct CommandEnvs<'a> { /* private fields */ }
```

`std::process::CommandEnvs`. Stable since 1.57.0.

An iterator over the command environment variables.

This struct is created by
[`Command::get_envs`](command-struct/get-envs-and-get-resolved-envs.md#get_envs). See its
documentation for more.

### Trait implementations

```rust
impl<'a> Iterator for CommandEnvs<'a>
impl<'a> ExactSizeIterator for CommandEnvs<'a>
impl<'a> Debug for CommandEnvs<'a>
```

## `CommandResolvedEnvs` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct CommandResolvedEnvs { /* private fields */ }
```

`std::process::CommandResolvedEnvs`. Nightly-only: `command_resolved_envs`.

An iterator over the fully resolved environment variables.

This struct is created by
[`Command::get_resolved_envs`](command-struct/get-envs-and-get-resolved-envs.md#get_resolved_envs). See its
documentation for more.

### Trait implementations

```rust
impl Debug for CommandResolvedEnvs
impl Iterator for CommandResolvedEnvs
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs#L1417), [`env.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sys/process/env.rs).
