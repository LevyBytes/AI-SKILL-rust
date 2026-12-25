# `-Z link-native-libraries`, `--extern` options, `-Z embed-metadata` and `-Z wasm-proc-macros`

## `link-native-libraries`

This option allows ignoring libraries specified in `#[link]` attributes instead of passing them to the linker.
This can be useful in build systems that manage native libraries themselves and pass them manually,
e.g. with `-Clink-arg`.

- `yes` - Pass native libraries to the linker. Default.
- `no` - Don't pass native libraries to the linker.

## `--extern` Options

* Tracking issue for `--extern` crate modifiers: [#98405](https://github.com/rust-lang/rust/issues/98405)
* Tracking issue for `noprelude`: [#98398](https://github.com/rust-lang/rust/issues/98398)
* Tracking issue for `priv`: [#98399](https://github.com/rust-lang/rust/issues/98399)
* Tracking issue for `nounused`: [#98400](https://github.com/rust-lang/rust/issues/98400)
* Tracking issue for `force`: [#111302](https://github.com/rust-lang/rust/issues/111302)

The behavior of the `--extern` flag can be modified with `noprelude`, `priv` or `nounused` options.

This is unstable feature, so you have to provide `-Zunstable-options` to enable it.

### Examples

Use your own build of the `core` crate.

`rustc main.rs -Z unstable-options --extern noprelude:core=libcore.rlib`

To use multiple options, separate them with a comma:

`rustc main.rs -Z unstable-options --extern noprelude,priv,nounused:mydep=mydep.rlib`

### Options

* `noprelude`: Do not add the crate to the external prelude. If used, it will need to be imported using `extern crate`.
  This is used by the [build-std project](https://github.com/rust-lang/wg-cargo-std-aware/) to simulate compatibility with sysroot-only crates.
* `priv`: Mark the crate as a private dependency for the [`exported_private_dependencies`](../../../compiler/lint-list/names-and-imports/exported-private-dependencies-lint.md) lint.
* `nounused`: Suppress [`unused-crate-dependencies`](../../../compiler/lint-list/unused-code/unused-crate-dependencies-lint.md) warnings for the crate.
* `force`: Resolve the crate as if it is used, even if it is not used. This can be used to satisfy compilation session requirements like the presence of an allocator or panic handler.

## `embed-metadata`

This option instructs `rustc` to include the full metadata in `rlib` and `dylib` crate types. The default value is `yes` (enabled). If disabled (`no`), only stub metadata will be stored in these files, to reduce their size on disk. When using `-Zembed-metadata=no`, you will probably want to use `--emit=metadata` to produce the full metadata into a separate `.rmeta` file.

## `wasm-proc-macros`

This option controls whether to enable support for compiling and loading
`--crate-type=proc-macro` to/from WASM rather than the normal host dylib target.

Currently we expect that proc macros are compiled to the `wasm32-wasip2`
target. The exact target will likely change in the future. When this flag is
passed, both regular dylib proc macros and wasm proc macros are supported.

Source: [`link-native-libraries`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags/link-native-libraries.html), [`extern-options`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags/extern-options.html), [`embed-metadata`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags/embed-metadata.html), [`wasm-proc-macros`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags/wasm-proc-macros.html).
