# Rust 1.3.0 (2015-09-17): Breaking Changes

* The [new object lifetime defaults](https://github.com/rust-lang/rfcs/blob/master/text/1156-adjust-default-object-bounds.md) have been [turned
  on](https://github.com/rust-lang/rust/pull/27045) after a cycle of warnings about the change.
* There is a known [regression](https://github.com/rust-lang/rust/issues/27248) in how object lifetime elision is
  interpreted, the proper solution for which is undetermined.
* The `#[prelude_import]` attribute, an internal implementation
  detail, was accidentally stabilized previously. [It has been put
  behind the `prelude_import` feature gate](https://github.com/rust-lang/rust/pull/26699). This change is
  believed to break no existing code.
* The behavior of [`size_of_val`](../../core/mem/size-of-val-function.md) and [`align_of_val`](../../core/mem/align-of-and-align-of-val.md) is
  [more sane for dynamically sized types](https://github.com/rust-lang/rust/pull/27351). Code that relied on
  the previous behavior is thought to be broken.
* The `dropck` rules, which checks that destructors can't access
  destroyed values, [have been updated](../../unsafe-rust/ownership/drop-check/drop-order-and-the-outlives-relationship.md) to match the
  [RFC](https://github.com/rust-lang/rfcs/blob/master/text/0769-sound-generic-drop.md). This fixes some soundness holes, and as such will
  cause some previously-compiling code to no longer build.

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
