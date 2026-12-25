# Variant visibility

r[items.enum.variant-visibility]

Enum variants syntactically allow a [Visibility](../../names/visibility-and-privacy.md) annotation, but this is rejected when the enum is validated. This allows items to be parsed with a unified syntax across different contexts where they are used.

```rust
macro_rules! mac_variant {
    ($vis:vis $name:ident) => {
        enum $name {
            $vis Unit,

            $vis Tuple(u8, u16),

            $vis Struct { f: u8 },
        }
    }
}

// Empty `vis` is allowed.
mac_variant! { E }

// This is allowed, since it is removed before being validated.
#[cfg(false)]
enum E {
    pub U,
    pub(crate) T(u8),
    pub(super) T { f: String },
}
```

Source: [`enumerations`](https://doc.rust-lang.org/1.100.1/reference/items/enumerations.html#variant-visibility).
