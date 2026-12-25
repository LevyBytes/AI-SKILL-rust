# `-Z staticlib-hide-internal-symbols`, `-Z staticlib-rename-internal-symbols` and `-Z no-unique-section-names`

## `staticlib-hide-internal-symbols`

When building a `staticlib`, this option hides all non-exported Rust-internal
symbols. On ELF targets, this sets `STV_HIDDEN` visibility. On Apple (Mach-O)
targets, this sets the `N_PEXT` (private external) bit.

This is a lightweight, zero-overhead operation: only the visibility/type byte of
each internal symbol is modified in-place.

Only symbols explicitly exported via `#[no_mangle]` or `#[export_name]` are left
unchanged. All other `GLOBAL`/`WEAK` symbols (including `pub(crate)` and `pub`
items without `#[no_mangle]`) are hidden.

This option can only be used with `--crate-type staticlib`. Using it with
other crate types will result in a compilation warning.

Supported on ELF targets (Linux, BSD, etc.) and Apple targets (macOS, iOS, etc.).
On unsupported targets (Windows), a warning is emitted and the flag has no effect.

This option can be combined with `-Zstaticlib-rename-internal-symbols`.
When both are enabled, symbols are both renamed and hidden.

### Comparison with `-Zdefault-visibility=hidden`

`-Zdefault-visibility=hidden` sets visibility at LLVM IR codegen time. It targets
shared objects (`cdylib`/`dylib`) and only affects the current crate's codegen.

`-Zstaticlib-hide-internal-symbols` patches visibility bytes post-compilation in
the final `.a` archive, which includes object files from all upstream static
dependencies. This means internal symbols from the entire dependency tree are
hidden, not just those from the current crate. Hidden symbols are also excluded
from the linker's global symbol table, which can slightly reduce final binary size.

## `staticlib-rename-internal-symbols`

When building a `staticlib`, this option renames all non-exported Rust-internal
symbols by appending a `_rs{hash}` suffix. This prevents symbol collisions when
multiple Rust static libraries are linked into the same final binary.

This option only renames symbols; it does not change their visibility.
Use `-Zstaticlib-hide-internal-symbols` in addition if you also want to hide
internal symbols.

Only symbols explicitly exported via `#[no_mangle]` or `#[export_name]` are left
unchanged. All other `GLOBAL`/`WEAK` symbols (including `pub(crate)` and `pub`
items without `#[no_mangle]`) are renamed.

This option can only be used with `--crate-type staticlib`. Using it with
other crate types will result in a compilation warning.

Supported on ELF targets (Linux, BSD, etc.) and Apple targets (macOS, iOS, etc.).
On unsupported targets (Windows), a warning is emitted and the flag has no effect.

## `no-unique-section-names`

This flag currently applies only to ELF-based targets using the LLVM codegen backend. It prevents the generation of unique ELF section names for each separate code and data item when `-Z function-sections` is also in use, which is the default for most targets. This option can reduce the size of object files, and depending on the linker, the final ELF binary as well.

For example, a function `func` will by default generate a code section called `.text.func`. Normally this is fine because the linker will merge all those `.text.*` sections into a single one in the binary. However, starting with [LLVM 12](https://github.com/llvm/llvm-project/commit/ee5d1a04), the backend will also generate unique section names for exception handling, so you would see a section name of `.gcc_except_table.func` in the object file and potentially in the final ELF binary, which could add significant bloat to programs that contain many functions.

This flag instructs LLVM to use the same `.text` and `.gcc_except_table` section name for each function, and it is analogous to Clang's `-fno-unique-section-names` option.

Source: [`staticlib-hide-internal-symbols`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags/staticlib-hide-internal-symbols.html), [`staticlib-rename-internal-symbols`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags/staticlib-rename-internal-symbols.html), [`no-unique-section-names`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags/no-unique-section-names.html).
