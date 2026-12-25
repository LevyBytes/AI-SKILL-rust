# `*-sys` packages: conventions for crates that bind a system library

Some Cargo packages that link to system libraries have a naming convention of
having a `-sys` suffix. Any package named `foo-sys` should provide two major
pieces of functionality:

* The library crate should link to the native library `libfoo`. This will often
  probe the current system for `libfoo` before resorting to building from
  source.
* The library crate should provide **declarations** for types and functions in
  `libfoo`, but **not** higher-level abstractions.

The set of `*-sys` packages provides a common set of dependencies for linking
to native libraries. There are a number of benefits earned from having this
convention of native-library-related packages:

* Common dependencies on `foo-sys` alleviates the rule about one package per
  value of `links`.
* Other `-sys` packages can take advantage of the `DEP_LINKS_KEY=value`
  environment variables to better integrate with other packages. See the
  ["Using another `sys` crate"](examples/using-another-sys-crate.md) example.
* A common dependency allows centralizing logic on discovering `libfoo` itself
  (or building it from source).
* These dependencies are easily [overridable](overriding-build-scripts.md).

It is common to have a companion package without the `-sys` suffix that
provides a safe, high-level abstractions on top of the sys package. For
example, the [`git2` crate](https://crates.io/crates/git2) provides a high-level interface to the
[`libgit2-sys` crate](https://crates.io/crates/libgit2-sys).

Source: [`build-scripts`](https://doc.rust-lang.org/1.100.1/cargo/reference/build-scripts.html#-sys-packages).
