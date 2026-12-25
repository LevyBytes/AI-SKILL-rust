# Name resolution: overall strategy and open questions

To perform the name resolution of the whole crate, the syntax tree is traversed
top-down and every encountered name is resolved.
This works for most kinds of names,
because at the point of use of a name it is already introduced in the [`Rib`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_resolve/late/struct.Rib.html)
hierarchy.

There are some exceptions to this.
Items are bit tricky, because they can be
used even before encountered ‒ therefore every block needs to be first scanned
for items to fill in its [`Rib`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_resolve/late/struct.Rib.html).

Other, even more problematic ones, are imports which need recursive fixed-point
resolution and macros, that need to be resolved and expanded before the rest of
the code can be processed.

Therefore, the resolution is performed in multiple stages.

## TODO: #16

This is a result of the first pass of learning the code.
It is definitely incomplete and not detailed enough.
It also might be inaccurate in places.
Still, it probably provides useful first guidepost to what happens in there.

* What exactly does it link to and how is that published and consumed by
  following stages of compilation?
* Who calls it and how it is actually used.
* Is it a pass and then the result is only used, or can it be computed
  incrementally?
* The overall strategy description is a bit vague.
* Where does the name `Rib` come from?
* Does this thing have its own tests, or is it tested only as part of some e2e
  testing?

Source: [`name-resolution`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/name-resolution.md#overall-strategy).
