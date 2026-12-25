# External blocks

- Open when writing `unsafe extern "C" { ... }` and the meaning of `safe` and `unsafe` items inside it is needed. [External blocks: declaring items from another language](external-blocks.md).
- Open when declaring a C function or global variable, or when passing its address as a function pointer. [External blocks: functions, statics and attributes on function parameters](foreign-functions-and-statics.md).
- Open when choosing between `"C"`, `"system"`, `"C-unwind"` and `"custom"` for a foreign interface. [Calling conventions and standard ABI strings](standard-abi-strings.md).
- Open when a function uses `"win64"`, `"sysv64"`, `"aapcs"`, `"fastcall"` or another convention tied to one processor. [Platform-specific ABI strings](platform-specific-abi-strings.md).
- Open when declaring a foreign function that ends in `...`, and its ABI string or a `safe` qualifier is in question. [Variadic functions in extern blocks](variadic-functions.md).
- Open when naming a native library to link and its `kind`, or a WebAssembly import module. [Attributes on extern blocks: the `link` attribute](the-link-attribute.md).
- Open when deciding whether a static native library is packed into an rlib, keeps all its object files, or is named without the usual prefix and suffix. [Linking modifiers: `bundle`, `whole-archive` and `verbatim`](linking-modifiers.md).
- Open when linking a Windows DLL without an import library, or when 32-bit symbol names are decorated. [`dylib` versus `raw-dylib`, and the `import_name_type` key](raw-dylib-and-the-import-name-type-key.md).
- Open when a foreign symbol has a different name than the Rust declaration for it. [The `link_name` attribute](the-link-name-attribute.md).
- Open when a DLL exports a function by number instead of by name. [The `link_ordinal` attribute](the-link-ordinal-attribute.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
