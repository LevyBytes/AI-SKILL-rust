# `std::thread::Builder` struct

`std::thread::Builder`.

```rust
#[must_use = "must eventually spawn the thread"]
pub struct Builder { /* private fields */ }
```

Stable since 1.0.0.

Thread factory, which can be used in order to configure the properties of
a new thread.

Methods can be chained on it in order to configure it.

The two configurations available are:

- [`name`](new-name-stack-size-and-no-hooks.md#name): specifies an [associated name for the thread](../configuring-threads-names-and-stack-size.md#naming-threads)
- [`stack_size`](new-name-stack-size-and-no-hooks.md#stack_size): specifies the [desired stack size for the thread](../configuring-threads-names-and-stack-size.md#stack-size)

The [`spawn`](spawn.md) method will take ownership of the builder and create an
[`io::Result`](../../../core/io/result-alias.md) to the thread handle with the given configuration.

The [`thread::spawn`](../spawn-function.md) free function uses a `Builder` with default
configuration and [`unwrap`](../../../core/result/result-enum/unwrap.md)s its return value.

You may want to use [`spawn`](spawn.md) instead of [`thread::spawn`](../spawn-function.md), when you want
to recover from a failure to launch a thread, indeed the free function will
panic where the `Builder` method will return a [`io::Result`](../../../core/io/result-alias.md).

## Examples

```rust
use std::thread;

let builder = thread::Builder::new();

let handler = builder.spawn(|| {
    // thread code
}).unwrap();

handler.join().unwrap();
```

## Trait implementations

```rust
impl Debug for Builder
```

Source: [`builder.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/builder.rs#L49).
