# `-L`, `--extern` and `--sysroot`: where `rustc` finds crates and libraries

## `-L`: add a directory to the library search path

The `-L` flag adds a path to search for external crates and libraries.

The kind of search path can optionally be specified with the form `-L KIND=PATH` where `KIND` may be one of:

- `dependency` -  Only search for transitive dependencies in this directory.
- `crate` -  Only search for this crate's direct dependencies in this
  directory.
- `native` - Only search for native libraries in this directory.
- `framework` -  Only search for macOS frameworks in this directory.
- `all` -  Search for all library kinds in this directory, except frameworks. This is the default
  if `KIND` is not specified.

## `--extern`: specify where an external library is located

This flag allows you to pass the name and location for an external crate of a
direct dependency. Indirect dependencies (dependencies of dependencies) are
located using the `-L` flag. The given crate name is
added to the [extern prelude](../../language/names/preludes/extern-prelude-and-no-std.md), similar to specifying `extern crate` within the
root module. The given crate name does not need to match the name
the library was built with.

Specifying `--extern` has one behavior difference from `extern crate`:
`--extern` merely makes the crate a _candidate_ for being linked; it does not
actually link it unless it's actively used. In rare occasions you may wish
to ensure a crate is linked even if you don't actively use it from your
code: for example, if it changes the global allocator or if it contains
`#[no_mangle]` symbols for use by other programming languages. In such
cases you'll need to use `extern crate`.

This flag may be specified multiple times. This flag takes an argument with
either of the following formats:

* `CRATENAME=PATH` -  Indicates the given crate is found at the given path.
* `CRATENAME` -  Indicates the given crate may be found in the search path,
  such as within the sysroot or via the `-L` flag.

The same crate name may be specified multiple times for different crate types.
If both an `rlib` and `dylib` are found, an internal algorithm is used to
decide which to use for linking. The [`-C prefer-dynamic`
flag](codegen-options/prefer-dynamic-rpath-and-dlltool.md#prefer-dynamic) may be used to influence which is used.

If the same crate name is specified with and without a path, the one with the
path is used and the pathless flag has no effect.

## `--sysroot`: Override the system root

The "sysroot" is where `rustc` looks for the crates that come with the Rust
distribution; this flag allows that to be overridden.

Source: [`command-line-arguments`](https://doc.rust-lang.org/1.100.1/rustc/command-line-arguments.html#-l-add-a-directory-to-the-library-search-path).
