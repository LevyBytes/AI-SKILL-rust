# Linking a native library: `cargo::rustc-link-lib`, `cargo::rustc-link-search` and `cargo::rustc-flags`

## `cargo::rustc-link-lib=LIB`

The `rustc-link-lib` instruction tells Cargo to link the given library using
the compiler's [`-l` flag](../../../../compiler/command-line-arguments/link-native-library.md). This is typically used to link a
native library using [FFI](../../../../unsafe-rust/ffi/binding-setup-with-libc-and-a-build-script.md).

The `LIB` string is passed directly to rustc, so it supports any syntax that
`-l` does. \
Currently the fully supported syntax for `LIB` is `[KIND[:MODIFIERS]=]NAME[:RENAME]`.

The `-l` flag is only passed to the library target of the package, unless
there is no library target, in which case it is passed to all targets. This is
done because all other targets have an implicit dependency on the library
target, and the given library to link should only be included once. This means
that if a package has both a library and a binary target, the *library* has
access to the symbols from the given lib, and the binary should access them
through the library target's public API.

The optional `KIND` may be one of `dylib`, `static`, or `framework`. See the
[rustc book](../../../../compiler/command-line-arguments/link-native-library.md) for more detail.

## `cargo::rustc-link-search=[KIND=]PATH`

The `rustc-link-search` instruction tells Cargo to pass the [`-L`
flag](../../../../compiler/command-line-arguments/library-search-path-extern-and-sysroot.md) to the compiler to add a directory to the library search
path.

The optional `KIND` may be one of `dependency`, `crate`, `native`,
`framework`, or `all`. See the [rustc book](../../../../compiler/command-line-arguments/library-search-path-extern-and-sysroot.md) for more detail.

These paths are also added to the [dynamic library search path environment
variable](../../environment-variables/variables-set-for-crates.md#dynamic-library-paths) if they are within
the `OUT_DIR`. Depending on this behavior is discouraged since this makes it
difficult to use the resulting binary. In general, it is best to avoid
creating dynamic libraries in a build script (using existing system libraries
is fine).

## `cargo::rustc-flags=FLAGS`

The `rustc-flags` instruction tells Cargo to pass the given space-separated
flags to the compiler. This only allows the `-l` and `-L` flags, and is
equivalent to using `rustc-link-lib` and
`rustc-link-search`.

Source: [`build-scripts`](https://doc.rust-lang.org/1.100.1/cargo/reference/build-scripts.html#rustc-link-lib).
