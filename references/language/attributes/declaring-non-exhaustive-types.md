# Type system attributes: `non_exhaustive`, where it applies and its effect on constructors

r[attributes.type-system]

r[attributes.type-system.intro]
The following [attributes](attributes.md) are used for changing how a type can be used.

## The `non_exhaustive` attribute

r[attributes.type-system.non_exhaustive]

r[attributes.type-system.non_exhaustive.intro]
The *`non_exhaustive` attribute* indicates that a type or variant may have
more fields or variants added in the future.

r[attributes.type-system.non_exhaustive.allowed-positions]
It can be applied to [`struct`s](../items/structs.md), [`enum`s](../items/enumerations/enum-syntax-and-constructors.md), and `enum` variants.

r[attributes.type-system.non_exhaustive.syntax]
The `non_exhaustive` attribute uses the [MetaWord](meta-item-attribute-syntax.md) syntax and thus does not
take any inputs.

r[attributes.type-system.non_exhaustive.same-crate]
Within the defining crate, `non_exhaustive` has no effect.

The full example is in [declaring-non-exhaustive-types-example.rs](../../../assets/language/declaring-non-exhaustive-types-example.rs), 49 lines.

r[attributes.type-system.non_exhaustive.external-crate]
Outside of the defining crate, types annotated with `non_exhaustive` have limitations that
preserve backwards compatibility when new fields or variants are added.

r[attributes.type-system.non_exhaustive.construction]
Non-exhaustive types cannot be constructed outside of the defining crate:

- Non-exhaustive variants ([`struct`](../items/structs.md) or [`enum` variant](../items/enumerations/enum-syntax-and-constructors.md)) cannot be constructed
  with a [StructExpression](../statements-and-expressions/expressions/struct-expressions.md) \(including with [functional update syntax](../statements-and-expressions/expressions/field-values-and-functional-update-syntax.md#functional-update-syntax)).
- The implicitly defined same-named constant of a [unit-like struct](../items/structs.md),
  or the same-named constructor function of a [tuple struct](../items/structs.md),
  has a [visibility](../names/visibility-and-privacy.md) no greater than `pub(crate)`.
  That is, if the struct’s visibility is `pub`, then the constant or constructor’s visibility
  is `pub(crate)`, and otherwise the visibility of the two items is the same
  (as is the case without `#[non_exhaustive]`).
- [`enum`](../items/enumerations/enum-syntax-and-constructors.md) instances can be constructed.

The following examples of construction do not compile when outside the defining crate:

```rust,ignore
// These are types defined in an upstream crate that have been annotated as
// `#[non_exhaustive]`.
use upstream::{Config, Token, Id, Error, Message};

// Cannot construct an instance of `Config`; if new fields were added in
// a new version of `upstream` then this would fail to compile, so it is
// disallowed.
let config = Config { window_width: 640, window_height: 480 };

// Cannot construct an instance of `Token`; if new fields were added, then
// it would not be a unit-like struct any more, so the same-named constant
// created by it being a unit-like struct is not public outside the crate;
// this code fails to compile.
let token = Token;

// Cannot construct an instance of `Id`; if new fields were added, then
// its constructor function signature would change, so its constructor
// function is not public outside the crate; this code fails to compile.
let id = Id(5);

// Can construct an instance of `Error`; new variants being introduced would
// not result in this failing to compile.
let error = Error::Message("foo".to_string());

// Cannot construct an instance of `Message::Send` or `Message::Reaction`;
// if new fields were added in a new version of `upstream` then this would
// fail to compile, so it is disallowed.
let message = Message::Send { from: 0, to: 1, contents: "foo".to_string(), };
let message = Message::Reaction(0);

// Cannot construct an instance of `Message::Quit`; if this were converted to
// a tuple enum variant `upstream`, this would fail to compile.
let message = Message::Quit;
```

Source: [`type_system`](https://doc.rust-lang.org/1.100.1/reference/attributes/type_system.html).
