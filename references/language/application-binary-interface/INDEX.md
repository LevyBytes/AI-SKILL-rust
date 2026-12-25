# Application binary interface (ABI): symbols and sections

- Open when a static that no other item refers to must stay in the object file. [Application binary interface (ABI) and the `used` attribute](the-used-attribute.md).
- Open when a function or static must keep its plain identifier for the linker, or when the attribute without `unsafe(...)` is reported as an error. [The `no_mangle` attribute: exporting a symbol under its source name](the-no-mangle-attribute.md).
- Open when an item must stand in a named part of the object file, and it matters why that is unsafe. [The `link_section` attribute: placing a function or static in a section](the-link-section-attribute.md).
- Open when a function or static must be exported under a name that differs from its Rust identifier. [The `export_name` attribute: choosing the symbol name](the-export-name-attribute.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
