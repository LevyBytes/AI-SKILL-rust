# `-C metadata`, `-C extra-filename` and `-C symbol-mangling-version`: names of files and symbols

## metadata

This option allows you to control the metadata used for symbol mangling. This
takes a space-separated list of strings. Mangled symbols will incorporate a
hash of the metadata. This may be used, for example, to differentiate symbols
between two different versions of the same crate being linked.

## extra-filename

This option allows you to put extra data in each output filename. It takes a
string to add as a suffix to the filename. See the [`--emit`
flag](../emit-output-file-and-out-dir.md) for more information.

## symbol-mangling-version

This option controls the [name mangling](https://en.wikipedia.org/wiki/Name_mangling) format for encoding Rust item names
for the purpose of generating object code and linking.

Supported values for this option are:

* `v0` - The "v0" mangling scheme.

The default, if not specified, will use a compiler-chosen default which may
change in the future.

See the [Symbol Mangling](../../symbol-mangling/controlling-and-decoding-symbol-names.md) chapter for details on symbol mangling and the mangling format.

Source: [`codegen-options`](https://doc.rust-lang.org/1.100.1/rustc/codegen-options/index.html#metadata).
