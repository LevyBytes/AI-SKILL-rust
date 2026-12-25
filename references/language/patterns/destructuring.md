# Destructuring structs, enums and tuples

r[patterns.destructure]

r[patterns.destructure.intro]
Patterns can be used to *destructure* [structs](../items/structs.md), [enums](../items/enumerations/enum-syntax-and-constructors.md), and [tuples](../type-system/types/tuple-types.md). Destructuring breaks up a value into its component pieces. The syntax used is almost the same as when creating such values.

r[patterns.destructure.wildcard]
In a pattern whose [scrutinee](../appendices/glossary/expression-statement-scrutinee-and-turbofish.md#scrutinee) expression has a `struct`, `enum` or `tuple` type, a [wildcard pattern](wildcard-pattern.md) (`_`) stands in for a *single* data field, whereas an [et cetera](patterns.md) or [rest pattern](rest-pattern.md) (`..`) stands in for *all* the remaining fields of a particular variant.

r[patterns.destructure.named-field-shorthand]
When destructuring a data structure with named (but not numbered) fields, it is allowed to write `fieldname` as a shorthand for `fieldname: fieldname`.

```rust
# enum Message {
#     Quit,
#     WriteString(String),
#     Move { x: i32, y: i32 },
#     ChangeColor(u8, u8, u8),
# }
# let message = Message::Quit;
match message {
    Message::Quit => println!("Quit"),
    Message::WriteString(write) => println!("{}", &write),
    Message::Move{ x, y: 0 } => println!("move {} horizontally", x),
    Message::Move{ .. } => println!("other move"),
    Message::ChangeColor { 0: red, 1: green, 2: _ } => {
        println!("color change, red: {}, green: {}", red, green);
    }
};
```

Source: [`patterns`](https://doc.rust-lang.org/1.100.1/reference/patterns.html#destructuring).
