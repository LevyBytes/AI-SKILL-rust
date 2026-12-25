# Crate metadata: `CrateRoot`, SVH and `StableCrateId`

The metadata contains a wide swath of different elements.
This guide will not go into detail about every field it contains.
You are encouraged to browse the
[`CrateRoot`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_metadata/rmeta/struct.CrateRoot.html) definition to get a sense of the different elements it contains.
Everything about metadata encoding and decoding is in the [`rustc_metadata`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_metadata/index.html) package.

Here are a few highlights of things it contains:

* The version of the `rustc` compiler.
  The compiler will refuse to load files from any other version.
* The [Strict Version Hash](#strict-version-hash) (SVH).
  This helps ensure the correct dependency is loaded.
* The [Stable Crate Id](#stable-crate-id).
  This is a hash used to identify crates.
* Information about all the source files in the library.
  This can be used for a variety of things, such as diagnostics pointing to sources in a
  dependency.
* Information about exported macros, traits, types, and items.
  Generally,
  anything that's needed to be known when a path references something inside a crate dependency.
* Encoded [MIR](../../source-code-representation/the-mir-mid-level-ir/introduction-and-data-types.md).
  This is optional, and only encoded if needed for code generation.
  `cargo check` skips this for performance reasons.

## Strict Version Hash

The Strict Version Hash ([SVH](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_data_structures/svh/struct.Svh.html), also known as the "crate hash") is a 64-bit
hash that is used to ensure that the correct crate dependencies are loaded.
It is possible for a directory to contain multiple copies of the same dependency
built with different settings, or built from different sources.
The crate loader will skip any crates that have the wrong SVH.

The SVH is also used for the [incremental compilation](../../high-level-compiler-architecture/queries-demand-driven-compilation/incremental-compilation/basic-red-green-algorithm.md) session filename,
though that usage is mostly historic.

The hash includes a variety of elements:

* Hashes of the HIR nodes.
* All of the upstream crate hashes.
* All of the source filenames.
* Hashes of certain command-line flags (like `-C metadata` via the [Stable
  Crate Id](#stable-crate-id), and all CLI options marked with `[TRACKED]`).

See [`compute_hir_hash`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_ast_lowering/fn.compute_hir_hash.html) for where the hash is actually computed.

## Stable Crate Id

The [`StableCrateId`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/def_id/struct.StableCrateId.html) is a 64-bit hash used to identify different crates with
potentially the same name.
It is a hash of the crate name and all the
[`-C metadata`](../../../compiler/command-line-arguments/codegen-options/metadata-extra-filename-and-symbol-mangling.md#metadata) CLI options computed in [`StableCrateId::new`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/def_id/struct.StableCrateId.html#method.new).
It is used in a variety of places, such as symbol name mangling, crate loading, and
much more.

By default, all Rust symbols are mangled and incorporate the stable crate id.
This allows multiple versions of the same crate to be included together.
Cargo automatically generates `-C metadata` hashes based on a variety of factors, like
the package version, source, and target kind (a lib and test can have the same
crate name, so they need to be disambiguated).

Source: [`libs-and-metadata`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/backend/libs-and-metadata.md#metadata).
