# Intrinsics about the running function: `caller_location`, `return_address` and `rustc_peek`

## `caller_location`

```rust
pub const fn caller_location() -> &'static Location<'static>
```

`std::intrinsics::caller_location`, also `core::intrinsics::caller_location`. Nightly-only: `core_intrinsics`.

Gets a reference to a static `Location` indicating where it was called.

[Safe to call, unlike most intrinsics](abort-breakpoint-and-catch-unwind.md#abort).

Consider using [`core::panic::Location::caller`](../panic/location-struct/caller.md) instead.

## `return_address`

```rust
pub fn return_address() -> *const ()
```

`std::intrinsics::return_address`, also `core::intrinsics::return_address`. Nightly-only: `core_intrinsics`.

Returns the return address of the caller function (after inlining) in a best-effort manner or a null pointer if it is not supported on the current backend.
Returning an accurate value is a quality-of-implementation concern, but no hard guarantees are
made about the return value: formally, the intrinsic non-deterministically returns
an arbitrary pointer without provenance.

Note that unlike most intrinsics, this is safe to call. This is because it only finds the return address of the immediate caller, which is guaranteed to be possible.
Other forms of the corresponding gcc or llvm intrinsic (which can have wildly unpredictable results or even crash at runtime) are not exposed.

## `rustc_peek`

```rust
pub fn rustc_peek<T>(_: T) -> T
```

`std::intrinsics::rustc_peek`, also `core::intrinsics::rustc_peek`. Nightly-only: `core_intrinsics`.

Magic intrinsic that derives its meaning from attributes
attached to the function.

For example, dataflow uses this to inject static assertions so
that `rustc_peek(potentially_uninitialized)` would actually
double-check that dataflow did indeed compute that it is
uninitialized at that point in the control flow.

This intrinsic should not be used outside of the compiler.

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L615).
