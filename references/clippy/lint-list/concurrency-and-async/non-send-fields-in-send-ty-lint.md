# `clippy::non_send_fields_in_send_ty` (nursery)

Group: `clippy::nursery`. Default level: allow. Added in: 1.57.0.

Message: there is a field that is not safe to be sent to another thread in a `Send` struct

## What it does

This lint warns about a `Send` implementation for a type that
contains fields that are not safe to be sent across threads.
It tries to detect fields that can cause a soundness issue
when sent to another thread (e.g., `Rc`) while allowing `!Send` fields
that are expected to exist in a `Send` type, such as raw pointers.

## Why is this bad?

Sending the struct to another thread effectively sends all of its fields,
and the fields that do not implement `Send` can lead to soundness bugs
such as data races when accessed in a thread
that is different from the thread that created it.

See:

* [*The Rustonomicon* about *Send and Sync*](../../../unsafe-rust/concurrency/send-and-sync.md)
* [The documentation of `Send`](../../../core/marker/send-trait.md)

## Known Problems

This lint relies on heuristics to distinguish types that are actually
unsafe to be sent across threads and `!Send` types that are expected to
exist in  `Send` type. Its rule can filter out basic cases such as
`Vec<*const T>`, but it's not perfect. Feel free to create an issue if
you have a suggestion on how this heuristic can be improved.

## Example

```rust,ignore
struct ExampleStruct<T> {
    rc_is_not_send: Rc<String>,
    unbounded_generic_field: T,
}

// This impl is unsound because it allows sending `!Send` types through `ExampleStruct`
unsafe impl<T> Send for ExampleStruct<T> {}
```

Use thread-safe types like [`std::sync::Arc`](../../../alloc/sync/arc-struct/arc-struct.md)
or specify correct bounds on generic type parameters (`T: Send`).

## Configuration

- [`enable-raw-pointer-heuristic-for-send`](../../configuration/lint-configuration/send-await-mutability-and-unsafe-macro-options.md#enable-raw-pointer-heuristic-for-send): Whether to apply the raw pointer heuristic to determine if a type is `Send`. (default: `true`)

Source: [`non_send_fields_in_send_ty.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/non_send_fields_in_send_ty.rs#L14).
