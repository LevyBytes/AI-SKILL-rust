# HAL Design Patterns

This chapter aims to collect various useful design patterns for embedded Rust.

- Open when reviewing a HAL crate against all recommendations, or choosing its name. [HAL Design Patterns Checklist and Naming (C-CRATE-NAME)](checklist-and-crate-naming.md).
- Open when a wrapper should give its raw peripheral back, or the crate should expose its PAC and `embedded-hal` traits. [Interoperability of HAL crates (C-FREE, C-REEXPORT-PAC, C-HAL-TRAITS)](interoperability.md).
- Open when choosing between constructors and extension traits, or when to add `#[inline]`. [Predictability of HAL crates (C-CTOR, C-INLINE)](predictability.md).
- Open when designing one type per pin and a `split` method for each port. [Recommendations for GPIO Interfaces: Pin types are zero-sized by default (C-ZST-PIN)](pin-types-are-zero-sized.md).
- Open when code should handle pins of different numbers or ports as one type at run time. [Pin types provide methods to erase pin and port (C-ERASED-PIN)](erased-pin-types.md).
- Open when reading an output pin or driving an input pin should not compile. [Pin state should be encoded as type parameters (C-PIN-STATE)](pin-state-as-type-parameters.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).

Source: [`design-patterns`](https://doc.rust-lang.org/1.100.1/embedded-book/design-patterns/index.html). CC BY-SA 4.0, split and reformatted.
