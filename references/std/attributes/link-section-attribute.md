# Attribute `link_section`

Places a function or static in a specific object-file section.

The `link_section` attribute specifies the section of the generated object file where a
function or static is placed. Section names and their meaning are target-specific.

```rust,no_run
# #[cfg(target_os = "linux")] {
#[unsafe(link_section = ".example_section")]
pub static VALUE: u32 = 42;
# }
```

Incorrectly placing code or data in a section can violate requirements imposed by the target,
linker, or runtime. For example, placing mutable data in a read-only section may result in
undefined behavior. For this reason, `link_section` is an unsafe attribute.

Starting with the 2024 edition, the attribute must be written using the `unsafe(...)` syntax.
Earlier editions also permit `#[link_section = "..."]`.

For more information, see the Reference on [the `link_section` attribute](../../language/application-binary-interface/the-link-section-attribute.md).

Source: [`attribute_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/attribute_docs.rs#L559).
