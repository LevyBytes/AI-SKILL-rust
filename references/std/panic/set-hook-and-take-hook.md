# `std::panic::set_hook` and `take_hook`

## `set_hook`

```rust
pub fn set_hook(hook: Box<dyn Fn(&PanicHookInfo<'_>) + Sync + Send + 'static>)
```

`std::panic::set_hook`. Stable since 1.10.0.

Registers a custom panic hook, replacing the previously registered hook.

The panic hook is invoked when a thread panics, but before the panic runtime
is invoked. As such, the hook will run with both the aborting and unwinding
runtimes.

The default hook, which is registered at startup, prints a message to standard error and
generates a backtrace if requested. This behavior can be customized using the `set_hook` function.
The current hook can be retrieved while reinstating the default hook with the `take_hook`
function.

The hook is provided with a `PanicHookInfo` struct which contains information
about the origin of the panic, including the payload passed to `panic!` and
the source code location from which the panic originated.

The panic hook is a global resource.

### Panics

Panics if called from a panicking thread.

### Examples

The following will print "Custom panic hook":

```rust,should_panic
use std::panic;

panic::set_hook(Box::new(|_| {
    println!("Custom panic hook");
}));

panic!("Normal panic");
```

## `take_hook`

```rust
pub fn take_hook() -> Box<dyn Fn(&PanicHookInfo<'_>) + Sync + Send + 'static>
```

`std::panic::take_hook`. Stable since 1.10.0.

Unregisters the current panic hook and returns it, registering the default hook
in its place.

*See also the function `set_hook`.*

If the default hook is registered it will be returned, but remain registered.

### Panics

Panics if called from a panicking thread.

### Examples

The following will print "Normal panic":

```rust,should_panic
use std::panic;

panic::set_hook(Box::new(|_| {
    println!("Custom panic hook");
}));

let _ = panic::take_hook();

panic!("Normal panic");
```

Source: [`panicking.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/panicking.rs#L140).
