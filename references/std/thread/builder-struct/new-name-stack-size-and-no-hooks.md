# `Builder`: configuring a thread with `new`, `name`, `stack_size` and `no_hooks`

## `new`

```rust
pub fn new() -> Builder
```

`impl Builder`. Stable since 1.0.0.

Generates the base configuration for spawning a thread, from which
configuration methods can be chained.

### Examples

```rust
use std::thread;

let builder = thread::Builder::new()
                              .name("foo".into())
                              .stack_size(32 * 1024);

let handler = builder.spawn(|| {
    // thread code
}).unwrap();

handler.join().unwrap();
```

## `name`

```rust
pub fn name(self, name: String) -> Builder
```

`impl Builder`. Stable since 1.0.0.

Names the thread-to-be. Currently the name is used for identification
only in panic messages.

The name must not contain null bytes (`\0`).

For more information about named threads, see
[this module-level documentation](../configuring-threads-names-and-stack-size.md#naming-threads).

### Examples

```rust
use std::thread;

let builder = thread::Builder::new()
    .name("foo".into());

let handler = builder.spawn(|| {
    assert_eq!(thread::current().name(), Some("foo"))
}).unwrap();

handler.join().unwrap();
```

## `stack_size`

```rust
pub fn stack_size(self, size: usize) -> Builder
```

`impl Builder`. Stable since 1.0.0.

Sets the size of the stack (in bytes) for the new thread.

The actual stack size may be greater than this value if
the platform specifies a minimal stack size.

For more information about the stack size for threads, see
[this module-level documentation](../configuring-threads-names-and-stack-size.md#stack-size).

### Examples

```rust
use std::thread;

let builder = thread::Builder::new().stack_size(32 * 1024);
```

## `no_hooks`

```rust
pub fn no_hooks(self) -> Builder
```

`impl Builder`. Nightly-only: `thread_spawn_hook`.

Disables running and inheriting [spawn hooks](../add-spawn-hook-function.md).

Use this if the parent thread is in no way relevant for the child thread.
For example, when lazily spawning threads for a thread pool.

Source: [`builder.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/builder.rs#L78).
