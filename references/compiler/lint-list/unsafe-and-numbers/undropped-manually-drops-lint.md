# `undropped_manually_drops` lint (deny by default)

The `undropped_manually_drops` lint check for calls to `std::mem::drop`
and `std::ptr::drop_in_place` where the dropped value is `std::mem::ManuallyDrop`
which doesn't drop.

## Example

```rust,compile_fail
struct S;
drop(std::mem::ManuallyDrop::new(S));
```

This will produce:

```text
error: calls to `std::mem::drop` with `std::mem::ManuallyDrop` instead of the inner value does nothing
 --> lint_example.rs:3:1
  |
3 | drop(std::mem::ManuallyDrop::new(S));
  | ^^^^^------------------------------^
  |      |
  |      argument has type `ManuallyDrop<S>`
  |
  = note: `#[deny(undropped_manually_drops)]` on by default
help: use `std::mem::ManuallyDrop::into_inner` to get the inner value
  |
3 | drop(std::mem::ManuallyDrop::into_inner(std::mem::ManuallyDrop::new(S)));
  |      +++++++++++++++++++++++++++++++++++                              +
```

## Explanation

`ManuallyDrop` does not drop it's inner value so calling `std::mem::drop` will
not drop the inner value of the `ManuallyDrop` either.

Source: [`deny-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/deny-by-default.html#undropped-manually-drops).
