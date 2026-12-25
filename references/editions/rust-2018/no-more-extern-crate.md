# No more `extern crate`, with an exception for sysroot crates, and importing macros with `use`

## No more `extern crate`

This one is quite straightforward: you no longer need to write `extern crate` to
import a crate into your project. Before:

```rust,ignore
// Rust 2015

extern crate futures;

mod submodule {
    use futures::Future;
}
```

After:

```rust,ignore
// Rust 2018

mod submodule {
    use futures::Future;
}
```

Now, to add a new crate to your project, you can add it to your `Cargo.toml`,
and then there is no step two. If you're not using Cargo, you already had to pass
`--extern` flags to give `rustc` the location of external crates, so you'd just
keep doing what you were doing there as well.

## An exception

There's one exception to this rule, and that's the "sysroot" crates. These are the
crates distributed with Rust itself.

Usually these are only needed in very specialized situations. Starting in
1.41, `rustc` accepts the `--extern=CRATE_NAME` flag which automatically adds
the given crate name in a way similar to `extern crate`. Build tools may use
this to inject sysroot crates into the crate's prelude. Cargo does not have a
general way to express this, though it uses it for `proc_macro` crates.

Some examples of needing to explicitly import sysroot crates are:

* [`std`](../../std/std-crate-and-what-its-documentation-contains.md): Usually this is not necessary, because `std` is automatically
  imported unless the crate is marked with [`#![no_std]`](../../language/names/preludes/extern-prelude-and-no-std.md#the-no_std-attribute).
* [`core`](../../core/core-crate.md): Usually this is not necessary, because `core` is automatically
  imported, unless the crate is marked with [`#![no_core]`](https://github.com/rust-lang/rust/issues/29639). For
  example, some of the internal crates used by the standard library itself
  need this.
* [`proc_macro`](../../compiler-crates/proc-macro/proc-macro-crate.md): This is automatically imported by Cargo if it is a
  proc-macro crate starting in 1.42. `extern crate proc_macro;` would be
  needed if you want to support older releases, or if using another build tool
  that does not pass the appropriate `--extern` flags to `rustc`.
* [`alloc`](../../alloc/alloc-crate.md): Items in the `alloc` crate are usually accessed via re-exports in
  the `std` crate. If you are working with a `no_std` crate that supports
  allocation, then you may need to explicitly import `alloc`.
* [`test`](../../compiler-crates/test-harness/test-crate.md): This is only available on the [nightly channel](../../book/appendix/stability-without-stagnation.md), and is usually
  only used for the unstable benchmark support.

## Macros

One other use for `extern crate` was to import macros; that's no longer needed.
Macros may be imported with `use` like any other item. For example, the
following use of `extern crate`:

```rust,ignore
#[macro_use]
extern crate bar;

fn main() {
    baz!();
}
```

Can be changed to something like the following:

```rust,ignore
use bar::baz;

fn main() {
    baz!();
}
```

Source: [`path-changes`](https://doc.rust-lang.org/1.100.1/edition-guide/rust-2018/path-changes.html#no-more-extern-crate).
