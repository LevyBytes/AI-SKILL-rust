# `#[track_caller]`: reading the location, and in `const`

## Reading caller location

Previously, `panic!` made use of the `file!()`, `line!()`, and `column!()` macros to construct a
[`Location`](../../../../core/panic/location-struct/location-struct.md) pointing to where the panic occurred.
These macros couldn't be given an overridden location,
so functions which intentionally invoked `panic!` couldn't provide their own location,
hiding the actual source of error.

Internally, `panic!()` now calls [`core::panic::Location::caller()`](../../../../core/panic/location-struct/caller.md) to find out where it
was expanded.
This function is itself annotated with `#[track_caller]` and wraps the
[`caller_location`](../../../../core/intrinsics/caller-location-return-address-and-rustc-peek.md) compiler intrinsic implemented by rustc.
This intrinsic is easiest explained in terms of how it works in a `const` context.

## Caller location in `const`

There are two main phases to returning the caller location in a const context: walking up the stack
to find the right location and allocating a const value to return.

### Finding the right `Location`

In a const context we "walk up the stack" from where the intrinsic is invoked, stopping when we
reach the first function call in the stack which does *not* have the attribute.
This walk is in [`InterpCx::find_closest_untracked_caller_location()`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_const_eval/interpret/struct.InterpCx.html#method.find_closest_untracked_caller_location).

Starting at the bottom, we iterate up over stack [`Frame`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_const_eval/interpret/struct.Frame.html)s in the
[`InterpCx::stack`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_const_eval/interpret/struct.InterpCx.html#structfield.stack), calling
[`InstanceKind::requires_caller_location`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/instance/enum.InstanceKind.html#method.requires_caller_location) on the
[`Instance`s from each `Frame`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_const_eval/interpret/struct.Frame.html#structfield.instance).
We stop once we find one that returns `false` and
return the span of the *previous* frame which was the "topmost" tracked function.

### Allocating a static `Location`

Once we have a `Span`, we need to allocate static memory for the `Location`, which is performed by
the [`TyCtxt::const_caller_location()`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/struct.TyCtxt.html#method.const_caller_location) query.
Internally this calls [`InterpCx::alloc_caller_location()`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_const_eval/interpret/struct.InterpCx.html#method.alloc_caller_location) and results in a unique
[memory kind](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_const_eval/interpret/enum.MemoryKind.html#variant.CallerLocation) (`MemoryKind::CallerLocation`).
The SSA codegen backend is able to emit code for these same values,
and we use this code there as well.

Once our `Location` has been allocated in static memory, our intrinsic returns a reference to it.

Source: [`implicit-caller-location`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/backend/implicit-caller-location.md#reading-caller-location).
