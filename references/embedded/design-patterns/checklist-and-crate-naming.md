# HAL Design Patterns Checklist and Naming (C-CRATE-NAME)

## HAL Design Patterns

This is a set of common and recommended patterns for writing hardware
abstraction layers (HALs) for microcontrollers in Rust. These patterns are
intended to be used in addition to the existing [Rust API Guidelines](https://rust-lang.github.io/api-guidelines/) when
writing HALs for microcontrollers.

Checklist

- Naming
- [Interoperability](interoperability.md)
- [Predictability](predictability.md)
- [GPIO](pin-types-are-zero-sized.md)

## HAL Design Patterns Checklist

- **Naming** *(crate aligns with Rust naming conventions)*
  - [ ] The crate is named appropriately (C-CRATE-NAME)
- **Interoperability** *(crate interacts nicely with other library functionality)*
  - [ ] Wrapper types provide a destructor method ([C-FREE](interoperability.md))
  - [ ] HALs reexport their register access crate ([C-REEXPORT-PAC](interoperability.md))
  - [ ] Types implement the `embedded-hal` traits ([C-HAL-TRAITS](interoperability.md))
- **Predictability** *(crate enables legible code that acts how it looks)*
  - [ ] Constructors are used instead of extension traits ([C-CTOR](predictability.md))
- **GPIO Interfaces** *(GPIO Interfaces follow a common pattern)*
  - [ ] Pin types are zero-sized by default ([C-ZST-PIN](pin-types-are-zero-sized.md))
  - [ ] Pin types provide methods to erase pin and port ([C-ERASED-PIN](erased-pin-types.md))
  - [ ] Pin state should be encoded as type parameters ([C-PIN-STATE](pin-state-as-type-parameters.md))

## Naming

### The crate is named appropriately (C-CRATE-NAME)

HAL crates should be named after the chip or family of chips they aim to
support. Their name should end with `-hal` to distinguish them from register
access crates. The name should not contain underscores (use dashes instead).

Source: [`hal`](https://doc.rust-lang.org/1.100.1/embedded-book/design-patterns/hal/index.html), [`checklist`](https://doc.rust-lang.org/1.100.1/embedded-book/design-patterns/hal/checklist.html), [`naming`](https://doc.rust-lang.org/1.100.1/embedded-book/design-patterns/hal/naming.html). CC BY-SA 4.0, split and reformatted.
