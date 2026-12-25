# Crate loading: `CStore` and `CrateLocator`

Crate loading can have quite a few subtle complexities.
During [name resolution](../../source-code-representation/syntax-and-the-ast/name-resolution/basics.md), when an external crate is referenced (via an `extern crate` or
path), the resolver uses the [`CStore`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_metadata/creader/struct.CStore.html) which is responsible for finding
the crate libraries and loading the [metadata](metadata.md) for them.
After the dependency is loaded, the `CStore` will provide the information the resolver needs
to perform its job (such as expanding macros, resolving paths, etc.).

To load each external crate, the `CStore` uses a [`CrateLocator`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_metadata/locator/struct.CrateLocator.html) to
actually find the correct files for one specific crate.
There is some great documentation in the [`locator`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_metadata/locator/index.html) module that goes into detail on how loading
works, and I strongly suggest reading it to get the full picture.

The location of a dependency can come from several different places.
Direct dependencies are usually passed with `--extern` flags, and the loader can look
at those directly.
Direct dependencies often have references to their own dependencies, which need to be loaded, too.
These are usually found by
scanning the directories passed with the `-L` flag for any file whose metadata
contains a matching crate name and [SVH](metadata.md#strict-version-hash).
The loader will also look at the [sysroot](../../bootstrapping/what-is-a-sysroot.md) to find dependencies.

As crates are loaded, they are kept in the [`CStore`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_metadata/creader/struct.CStore.html) with the crate metadata
wrapped in the [`CrateMetadata`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_metadata/rmeta/decoder/struct.CrateMetadata.html) struct.
After resolution and expansion, the
`CStore` will make its way into the [`GlobalCtxt`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/struct.GlobalCtxt.html) for the rest of the compilation.

Source: [`libs-and-metadata`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/backend/libs-and-metadata.md#crate-loading).
