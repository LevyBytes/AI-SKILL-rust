# `std::env`: `vars` and `vars_os`

## `vars`

```rust
#[must_use]
pub fn vars() -> Vars
```

`std::env::vars`. Stable since 1.0.0.

Returns an iterator of (variable, value) pairs of strings, for all the
environment variables of the current process.

The returned iterator contains a snapshot of the process's environment
variables at the time of this invocation. Modifications to environment
variables afterwards will not be reflected in the returned iterator.

### Panics

While iterating, the returned iterator will panic if any key or value in the
environment is not valid unicode. If this is not desired, consider using
[`env::vars_os()`](#vars_os).

### Examples

```rust
// Print all environment variables.
for (key, value) in std::env::vars() {
    println!("{key}: {value}");
}
```

## `vars_os`

```rust
#[must_use]
pub fn vars_os() -> VarsOs
```

`std::env::vars_os`. Stable since 1.0.0.

Returns an iterator of (variable, value) pairs of OS strings, for all the
environment variables of the current process.

The returned iterator contains a snapshot of the process's environment
variables at the time of this invocation. Modifications to environment
variables afterwards will not be reflected in the returned iterator.

Note that the returned iterator will not check if the environment variables
are valid Unicode. If you want to panic on invalid UTF-8,
use the [`vars`](#vars) function instead.

### Examples

```rust
// Print all environment variables.
for (key, value) in std::env::vars_os() {
    println!("{key:?}: {value:?}");
}
```

Source: [`env.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/env.rs#L135).
