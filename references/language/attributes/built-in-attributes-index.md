# Built-in attributes index

r[attributes.builtin]

The following is an index of all built-in attributes.

- Conditional compilation
  - [`cfg`](../conditional-compilation/the-cfg-attribute.md) --- Controls conditional compilation.
  - [`cfg_attr`](../conditional-compilation/the-cfg-attr-attribute.md#the-cfg_attr-attribute) --- Conditionally includes attributes.

- Testing
  - [`test`](testing/the-test-attribute.md#the-test-attribute) --- Marks a function as a test.
  - [`ignore`](testing/the-ignore-attribute.md#the-ignore-attribute) --- Disables a test function.
  - [`should_panic`](testing/the-should-panic-attribute.md#the-should_panic-attribute) --- Indicates a test should generate a panic.

- Derive
  - [`derive`](the-derive-attribute.md) --- Automatic trait implementations.
  - [`automatically_derived`](the-automatically-derived-attribute.md#the-automatically_derived-attribute) --- Marker for implementations created by `derive`.

- Macros
  - [`macro_export`](../macros/macro-export-syntax-and-path-resolution.md) --- Exports a `macro_rules` macro for cross-crate use.
  - [`macro_use`](../macros/the-macro-use-attribute.md#the-macro_use-attribute) --- Expands macro visibility, or imports macros from other crates.
  - [`proc_macro`](../macros/the-proc-macro-attribute.md) --- Defines a function-like macro.
  - [`proc_macro_derive`](../macros/the-proc-macro-derive-attribute.md) --- Defines a derive macro.
  - [`proc_macro_attribute`](../macros/an-attribute-macro-and-what-it-does.md) --- Defines an attribute macro.

- Diagnostics
  - [`allow`](diagnostics/lint-levels-allow-expect-warn-deny-forbid.md#lint-check-attributes), [`expect`](diagnostics/lint-levels-allow-expect-warn-deny-forbid.md#lint-check-attributes), [`warn`](diagnostics/lint-levels-allow-expect-warn-deny-forbid.md#lint-check-attributes), [`deny`](diagnostics/lint-levels-allow-expect-warn-deny-forbid.md#lint-check-attributes), [`forbid`](diagnostics/lint-levels-allow-expect-warn-deny-forbid.md#lint-check-attributes) --- Alters the default lint level.
  - [`deprecated`](diagnostics/the-deprecated-attribute.md#the-deprecated-attribute) --- Generates deprecation notices.
  - [`must_use`](diagnostics/must-use-syntax-messages-and-types.md) --- Generates a lint for unused values.
  - [`diagnostic::on_unimplemented`](diagnostics/the-diagnostic-on-unimplemented-attribute.md#the-diagnosticon_unimplemented-attribute) --- Hints the compiler to emit a certain error message if a trait is not implemented.
  - [`diagnostic::do_not_recommend`](diagnostics/the-diagnostic-do-not-recommend-attribute.md#the-diagnosticdo_not_recommend-attribute) --- Hints the compiler to not show a certain trait impl in error messages.

- ABI, linking, symbols, and FFI
  - [`link`](../items/external-blocks/the-link-attribute.md#the-link-attribute) --- Specifies a native library to link with an `extern` block.
  - [`link_name`](../items/external-blocks/the-link-name-attribute.md#the-link_name-attribute) --- Specifies the name of the symbol for functions or statics in an `extern` block.
  - [`link_ordinal`](../items/external-blocks/the-link-ordinal-attribute.md#the-link_ordinal-attribute) --- Specifies the ordinal of the symbol for functions or statics in an `extern` block.
  - [`no_link`](../items/extern-crate-and-no-link.md#the-no_link-attribute) --- Prevents linking an extern crate.
  - [`repr`](../type-system/type-layout/representations.md) --- Controls type layout.
  - [`crate_type`](../crate-types-and-linkage.md) --- Specifies the type of crate (library, executable, etc.).
  - [`no_main`](../main-functions-and-no-main.md#the-no_main-attribute) --- Disables emitting the `main` symbol.
  - [`export_name`](../application-binary-interface/the-export-name-attribute.md) --- Specifies the exported symbol name for a function or static.
  - [`link_section`](../application-binary-interface/the-link-section-attribute.md) --- Specifies the section of an object file to use for a function or static.
  - [`no_mangle`](../application-binary-interface/the-no-mangle-attribute.md) --- Disables symbol name encoding.
  - [`used`](../application-binary-interface/the-used-attribute.md#the-used-attribute) --- Forces the compiler to keep a static item in the output object file.
  - [`crate_name`](../the-crate-name-attribute.md#the-crate_name-attribute) --- Specifies the crate name.

- Code generation
  - [`inline`](code-generation/the-inline-attribute.md#the-inline-attribute) --- Hint to inline code.
  - [`cold`](code-generation/the-cold-attribute.md#the-cold-attribute) --- Hint that a function is unlikely to be called.
  - [`naked`](code-generation/the-naked-attribute.md#the-naked-attribute) --- Prevent the compiler from emitting a function prologue and epilogue.
  - [`no_builtins`](code-generation/the-no-builtins-attribute.md#the-no_builtins-attribute) --- Disables use of certain built-in functions.
  - [`target_feature`](code-generation/target-features/the-target-feature-attribute.md#the-target_feature-attribute) --- Configure platform-specific code generation.
  - [`track_caller`](code-generation/the-track-caller-attribute.md#the-track_caller-attribute) --- Pass the parent call location to `std::panic::Location::caller()`.
  - [`instruction_set`](code-generation/the-instruction-set-attribute.md) --- Specify the instruction set used to generate a function's code.

- Documentation
  - `doc` --- Specifies documentation. See [The Rustdoc Book](../../rustdoc/how-to-write-documentation/the-doc-attribute/doc-text-and-included-files.md) for more information. [Doc comments](../lexical-structure/comments.md#doc-comments) are transformed into `doc` attributes.

- Preludes
  - [`no_std`](../names/preludes/extern-prelude-and-no-std.md#the-no_std-attribute) --- Removes std from the prelude.
  - [`no_implicit_prelude`](../names/preludes/the-no-implicit-prelude-attribute.md#the-no_implicit_prelude-attribute) --- Disables prelude lookups within a module.

- Modules
  - [`path`](../items/module-files-and-the-path-attribute.md#the-path-attribute) --- Specifies the filename for a module.

- Limits
  - [`recursion_limit`](the-recursion-limit-attribute.md#the-recursion_limit-attribute) --- Sets the maximum recursion limit for certain compile-time operations.
  - [`type_length_limit`](the-type-length-limit-attribute.md#the-type_length_limit-attribute) --- Sets the maximum size of a polymorphic type.

- Runtime
  - [`panic_handler`](../panic/the-panic-handler-attribute.md#the-panic_handler-attribute) --- Sets the function to handle panics.
  - [`global_allocator`](../the-global-allocator-attribute.md#the-global_allocator-attribute) --- Sets the global memory allocator.
  - [`windows_subsystem`](../the-windows-subsystem-attribute.md#the-windows_subsystem-attribute) --- Specifies the windows subsystem to link with.

- Features
  - `feature` --- Used to enable unstable or experimental compiler features. See [The Unstable Book](../../unstable-features/the-unstable-book.md) for features implemented in `rustc`.

- Type System
  - [`non_exhaustive`](declaring-non-exhaustive-types.md#the-non_exhaustive-attribute) --- Indicate that a type will have more fields/variants added in future.

- Debugger
  - [`debugger_visualizer`](debugger/the-debugger-visualizer-attribute.md#the-debugger_visualizer-attribute) --- Embeds a file that specifies debugger output for a type.
  - [`collapse_debuginfo`](debugger/the-collapse-debuginfo-attribute.md#the-collapse_debuginfo-attribute) --- Controls how macro invocations are encoded in debuginfo.

Source: [`attributes`](https://doc.rust-lang.org/1.100.1/reference/attributes.html#built-in-attributes-index).
