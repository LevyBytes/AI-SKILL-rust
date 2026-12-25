# `std::alloc::set_alloc_error_hook` and `take_alloc_error_hook`

## `set_alloc_error_hook`

```rust
pub fn set_alloc_error_hook(hook: fn(Layout))
```

`std::alloc::set_alloc_error_hook`. Nightly-only: `alloc_error_hook`.

Registers a custom allocation error hook, replacing any that was previously registered.

The allocation error hook is invoked when an infallible memory allocation fails - that is,
as a consequence of calling [`handle_alloc_error`](../../alloc/allocation/handle-alloc-error-function.md) - before the runtime aborts.

The allocation error hook is a global resource. [`take_alloc_error_hook`](#take_alloc_error_hook) may be used to
retrieve a previously registered hook and wrap or discard it.

### What the provided `hook` function should expect

The hook function is provided with a [`Layout`](../../core/alloc/layout-struct/layout-struct.md) struct which contains information
about the allocation that failed.

The hook function may choose to panic or abort; in the event that it returns normally, this
will cause an immediate abort.

Since [`take_alloc_error_hook`](#take_alloc_error_hook) is a safe function that allows retrieving the hook, the hook
function must be _sound_ to call even if no memory allocations were attempted.

### The default hook

The default hook, used if [`set_alloc_error_hook`](#set_alloc_error_hook) is never called, prints a message to
standard error (and then returns, causing the runtime to abort the process).
Compiler options may cause it to panic instead, and the default behavior may be changed
to panicking in future versions of Rust.

### Examples

```rust
#![feature(alloc_error_hook)]

use std::alloc::{Layout, set_alloc_error_hook};

fn custom_alloc_error_hook(layout: Layout) {
   panic!("memory allocation of {} bytes failed", layout.size());
}

set_alloc_error_hook(custom_alloc_error_hook);
```

## `take_alloc_error_hook`

```rust
pub fn take_alloc_error_hook() -> fn(Layout)
```

`std::alloc::take_alloc_error_hook`. Nightly-only: `alloc_error_hook`.

Unregisters the current allocation error hook, returning it.

*See also the function [`set_alloc_error_hook`](#set_alloc_error_hook).*

If no custom hook is registered, the default hook will be returned.

Source: [`alloc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/alloc.rs#L359).
