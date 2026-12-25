# The `link_section` attribute: placing a function or static in a section

r[abi.link_section]

r[abi.link_section.intro]
The *`link_section` attribute* specifies the section of the object file that a [function](../items/functions/functions.md) or [static](../items/static-items/static-items.md)'s content will be placed into.

r[abi.link_section.syntax]
The `link_section` attribute uses the [MetaNameValueStr](../attributes/meta-item-attribute-syntax.md) syntax to specify the section name.

```rust,no_run
# #[cfg(target_os = "linux")] {
#[unsafe(no_mangle)]
#[unsafe(link_section = ".example_section")]
pub static VAR1: u32 = 1;
# }
```

r[abi.link_section.unsafe]
This attribute is unsafe as it allows users to place data and code into sections of memory not expecting them, such as mutable data into read-only areas.

r[abi.link_section.duplicates]
Only the first use of `link_section` on an item has effect.

> [!NOTE]
> `rustc` lints against any use following the first with a future-compatibility warning. This may become an error in the future.

r[abi.link_section.edition2024]

> [!EDITION-2024]
> Before the 2024 edition it is allowed to use the `link_section` attribute without the `unsafe` qualification.

Source: [`abi`](https://doc.rust-lang.org/1.100.1/reference/abi.html#the-link_section-attribute).
