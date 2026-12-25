# Rust 1.0.0-alpha.2 (2015-02-20)

* ~1300 changes, numerous bugfixes

* Highlights

    * The various I/O modules were [overhauled](https://github.com/rust-lang/rfcs/blob/master/text/0517-io-os-reform.md) to reduce
      unnecessary abstractions and provide better interoperation with
      the underlying platform. The old `io` module remains temporarily
      at `std::old_io`.
    * The standard library now [participates in feature gating](https://github.com/rust-lang/rust/pull/21248),
      so use of unstable libraries now requires a `#![feature(...)]`
      attribute. The impact of this change is [described on the
      forum](https://users.rust-lang.org/t/psa-important-info-about-rustcs-new-feature-staging/82/5). [RFC](https://github.com/rust-lang/rfcs/blob/master/text/0507-release-channels.md).

* Language

    * `for` loops [now operate on the `IntoIterator` trait](https://github.com/rust-lang/rust/pull/20790),
      which eliminates the need to call `.iter()`, etc. to iterate
      over collections. There are some new subtleties to remember
      though regarding what sort of iterators various types yield, in
      particular that `for foo in bar { }` yields values from a move
      iterator, destroying the original collection. [RFC](https://github.com/rust-lang/rfcs/blob/master/text/0235-collections-conventions.md#intoiterator-and-iterable).
    * Objects now have [default lifetime bounds](https://github.com/rust-lang/rust/pull/22230), so you don't
      have to write `Box<Trait+'static>` when you don't care about
      storing references. [RFC](https://github.com/rust-lang/rfcs/blob/master/text/0599-default-object-bound.md).
    * In types that implement `Drop`, [lifetimes must outlive the
      value](https://github.com/rust-lang/rust/pull/21972). This will soon make it possible to safely
      implement `Drop` for types where `#[unsafe_destructor]` is now
      required. Read the [gorgeous RFC](https://github.com/rust-lang/rfcs/blob/master/text/0769-sound-generic-drop.md) for details.
    * The fully qualified \<T as Trait>::X syntax lets you set the Self
      type for a trait method or associated type. [RFC](https://github.com/rust-lang/rfcs/blob/master/text/0132-ufcs.md).
    * References to types that implement `Deref<U>` now [automatically
      coerce to references](https://github.com/rust-lang/rust/pull/21351) to the dereferenced type `U`,
      e.g. `&T where T: Deref<U>` automatically coerces to `&U`. This
      should eliminate many unsightly uses of `&*`, as when converting
      from references to vectors into references to
      slices. [RFC](https://github.com/rust-lang/rfcs/blob/master/text/0241-deref-conversions.md).
    * The explicit [closure kind syntax](https://github.com/rust-lang/rust/pull/21843) (`|&:|`, `|&mut:|`,
      `|:|`) is obsolete and closure kind is inferred from context.
    * [`Self` is a keyword](https://github.com/rust-lang/rust/pull/22158).

* Libraries

    * The `Show` and `String` formatting traits [have been
      renamed](https://github.com/rust-lang/rust/pull/21457) to `Debug` and `Display` to more clearly reflect
      their related purposes. Automatically getting a string
      conversion to use with `format!("{:?}", something_to_debug)` is
      now written `#[derive(Debug)]`.
    * Abstract [OS-specific string types](https://github.com/rust-lang/rust/pull/21488), `std::ff::{OsString, OsStr}`, provide strings in platform-specific encodings for easier
      interop with system APIs. [RFC](https://github.com/rust-lang/rfcs/blob/master/text/0517-io-os-reform.md).
    * The `boxed::into_raw` and `Box::from_raw` functions [convert
      between `Box<T>` and `*mut T`](https://github.com/rust-lang/rust/pull/21318), a common pattern for
      creating raw pointers.

* Tooling

    * Certain long error messages of the form 'expected foo found bar'
      are now [split neatly across multiple
      lines](https://github.com/rust-lang/rust/pull/19870). Examples in the PR.
    * On Unix Rust can be [uninstalled](https://github.com/rust-lang/rust/pull/22256) by running
      `/usr/local/lib/rustlib/uninstall.sh`.
    * The `#[rustc_on_unimplemented]` attribute, requiring the
      'on_unimplemented' feature, lets rustc [display custom error
      messages when a trait is expected to be implemented for a type
      but is not](https://github.com/rust-lang/rust/pull/20889).

* Misc

    * Rust is tested against a [LALR grammar](https://github.com/rust-lang/rust/pull/21452), which parses
      almost all the Rust files that rustc does.

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
