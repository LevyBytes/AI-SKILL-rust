# Symbol Mangling: controlling and decoding names

[Symbol name mangling](https://en.wikipedia.org/wiki/Name_mangling) is used by `rustc` to encode a unique name for symbols that are used during code generation.
The encoded names are used by the linker to associate the name with the thing it refers to.

The method for mangling the names can be controlled with the [`-C symbol-mangling-version`](../command-line-arguments/codegen-options/metadata-extra-filename-and-symbol-mangling.md#symbol-mangling-version) option.

## Per-item control

The [`#[no_mangle]` attribute](../../language/application-binary-interface/the-no-mangle-attribute.md) can be used on items to disable name mangling on that item.

The [`#[export_name]`attribute](../../language/application-binary-interface/the-export-name-attribute.md) can be used to specify the exact name that will be used for a function or static.

Items listed in an [`extern` block](../../language/items/external-blocks/external-blocks.md) use the identifier of the item without mangling to refer to the item.
The [`#[link_name]` attribute](../../language/items/external-blocks/the-link-name-attribute.md#the-link_name-attribute) can be used to change that name.

### WebAssembly import modules

On WebAssembly targets, foreign items in `extern` blocks can use the same import name without
conflicting when they use different [`#[link(wasm_import_module = "...")]`](../../language/items/external-blocks/the-link-attribute.md#the-link-attribute)
values.

## Decoding

The encoded names may need to be decoded in some situations.
For example, debuggers and other tooling may need to demangle the name so that it is more readable to the user.
Recent versions of `gdb` and `lldb` have built-in support for demangling Rust identifiers.
In situations where you need to do your own demangling, the [`rustc-demangle`](https://crates.io/crates/rustc-demangle) crate can be used to programmatically demangle names.
[`rustfilt`](https://crates.io/crates/rustfilt) is a CLI tool which can demangle names.

An example of running rustfilt:

```text
$ rustfilt _RNvCskwGfYPst2Cb_3foo16example_function
foo::example_function
```

## Mangling versions

There is currently one stable mangling scheme version - `v0`. On nightly builds, rustc supports
switching back to the `legacy` mangling scheme using [`-C symbol-mangling-version`](../command-line-arguments/codegen-options/metadata-extra-filename-and-symbol-mangling.md#symbol-mangling-version). The `v0`
mangling scheme is described in the [v0 Symbol Format](v0-format-and-grammar-notation.md) chapter.

Source: [`symbol-mangling`](https://doc.rust-lang.org/1.100.1/rustc/symbol-mangling/index.html).
