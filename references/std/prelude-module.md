# `std::prelude` module

Module `std::prelude`. Stable since 1.0.0.

## The Rust Prelude

Rust comes with a variety of things in its standard library. However, if
you had to manually import every single thing that you used, it would be
very verbose. But importing a lot of things that a program never uses isn't
good either. A balance needs to be struck.

The *prelude* is the list of things that Rust automatically imports into
every Rust program. It's kept as small as possible, and is focused on
things, particularly traits, which are used in almost every single Rust
program.

## Other preludes

Preludes can be seen as a pattern to make using multiple types more
convenient. As such, you'll find other preludes in the standard library,
such as [`std::io::prelude`](io/prelude-module.md). Various libraries in the Rust ecosystem may
also define their own preludes.

The difference between 'the prelude' and these other preludes is that they
are not automatically `use`'d, and must be imported manually. This is still
easier than importing all of their constituent components.

## Prelude contents

The items included in the prelude depend on the edition of the crate.
The first version of the prelude is used in Rust 2015 and Rust 2018,
and lives in [`std::prelude::v1`](edition-preludes.md).
[`std::prelude::rust_2015`](edition-preludes.md) and [`std::prelude::rust_2018`](edition-preludes.md) re-export this prelude.
It re-exports the following:

* [`std::marker::{Copy, Send, Sized, Sync, Unpin}`](../core/marker/marker-module.md),
  marker traits that indicate fundamental properties of types.
* [`std::ops::{Fn, FnMut, FnOnce}`](../core/ops/ops-module.md), and their analogous
  async traits, [`std::ops::{AsyncFn, AsyncFnMut, AsyncFnOnce}`](../core/ops/ops-module.md).
* [`std::ops::Drop`](../core/ops/ops-module.md), for implementing destructors.
* [`std::mem::drop`](../core/mem/mem-module.md), a convenience function for explicitly
  dropping a value.
* [`std::mem::{size_of, size_of_val}`](../core/mem/mem-module.md), to get the size of
  a type or value.
* [`std::mem::{align_of, align_of_val}`](../core/mem/mem-module.md), to get the
  alignment of a type or value.
* [`std::boxed::Box`](../alloc/boxed/boxed-module.md), a way to allocate values on the heap.
* [`std::borrow::ToOwned`](../alloc/borrow-module-and-to-owned.md), the conversion trait that defines
  [`to_owned`](../alloc/borrow-module-and-to-owned.md), the generic method for creating an owned type from a
  borrowed type.
* [`std::clone::Clone`](../core/clone/clone-module.md), the ubiquitous trait that defines
  [`clone`](../core/clone/clone-trait/clone-and-clone-from.md), the method for producing a copy of a value.
* [`std::cmp::{PartialEq, PartialOrd, Eq, Ord}`](../core/cmp/cmp-module.md), the
  comparison traits, which implement the comparison operators and are often
  seen in trait bounds.
* [`std::convert::{AsRef, AsMut, Into, From}`](../core/convert/convert-module.md), generic
  conversions, used by savvy API authors to create overloaded methods.
* [`std::default::Default`](../core/default-module.md), types that have default values.
* [`std::iter::{Iterator, Extend, IntoIterator, DoubleEndedIterator, ExactSizeIterator}`](../core/iter/iter-module-and-organization.md), iterators of various kinds.
* Most of the standard macros.
* [`std::option::Option::{self, Some, None}`](../core/option/option-module.md), a
  type which expresses the presence or absence of a value. This type is so
  commonly used, its variants are also exported.
* [`std::result::Result::{self, Ok, Err}`](../core/result/result-module.md), a type
  for functions that may succeed or fail. Like [`Option`](../core/option/option-enum/option-enum.md), its variants are
  exported as well.
* [`std::string::{String, ToString}`](../alloc/string/string-module.md), heap-allocated strings.
* [`std::vec::Vec`](../alloc/vec-macro.md), a growable, heap-allocated vector.

The prelude used in Rust 2021, [`std::prelude::rust_2021`](edition-preludes.md), includes all of the above,
and in addition re-exports:

* [`std::convert::{TryFrom, TryInto}`](../core/convert/convert-module.md).
* [`std::iter::FromIterator`](../core/iter/iter-module-and-organization.md).

The prelude used in Rust 2024, [`std::prelude::rust_2024`](edition-preludes.md), includes all of the above,
and in addition re-exports:

* [`std::future::{Future, IntoFuture}`](../core/future/future-trait.md).

Source: [`prelude`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/prelude/mod.rs).
