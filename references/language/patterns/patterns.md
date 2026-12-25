# Patterns: overview of kinds and places where they are used

r[patterns]

r[patterns.syntax]

```grammar,patterns
Pattern -> `|`? PatternNoTopAlt  ( `|` PatternNoTopAlt )*

PatternNoTopAlt ->
      PatternWithoutModernRange
    | ModernRangePattern

PatternWithoutModernRange ->
      LiteralPattern
    | IdentifierPattern
    | WildcardPattern
    | RestPattern
    | ReferencePattern
    | StructPattern
    | TupleStructPattern
    | TuplePattern
    | GroupedPattern
    | SlicePattern
    | PathPattern
    | MacroInvocation
    | ObsoleteRangePattern[^obsolete-range-edition]
```

r[patterns.intro]
Patterns are used to match values against structures and to, optionally, bind variables to values inside these structures. They are also used in variable declarations and parameters for functions and closures.

The pattern in the following example does four things:

* Tests if `person` has the `car` field filled with something.
* Tests if the person's `age` field is between 13 and 19, and binds its value to the `person_age` variable.
* Binds a reference to the `name` field to the variable `person_name`.
* Ignores the rest of the fields of `person`. The remaining fields can have any value and are not bound to any variables.

```rust
# struct Car;
# struct Computer;
# struct Person {
#     name: String,
#     car: Option<Car>,
#     computer: Option<Computer>,
#     age: u8,
# }
# let person = Person {
#     name: String::from("John"),
#     car: Some(Car),
#     computer: None,
#     age: 15,
# };
if let
    Person {
        car: Some(_),
        age: person_age @ 13..=19,
        name: ref person_name,
        ..
    } = person
{
    println!("{} has a car and is {} years old.", person_name, person_age);
}
```

r[patterns.use]
Patterns are used in:

r[patterns.let]

* [`let` declarations](../statements-and-expressions/statements/item-and-let-declaration-statements.md#let-statements)

r[patterns.param]

* [Function](../items/functions/functions.md) and [closure](../statements-and-expressions/expressions/closure-expressions.md) parameters

r[patterns.match]

* [`match` expressions](../statements-and-expressions/expressions/match-expressions/scrutinee-and-arms.md)

r[patterns.if-let]

* [`if let` expressions](../statements-and-expressions/expressions/if-expressions/if-conditions-and-branches.md)

r[patterns.while-let]

* [`while let` expressions](../statements-and-expressions/expressions/loop-expressions/while-let-patterns.md#while-let-patterns)

r[patterns.for]

* [`for` expressions](../statements-and-expressions/expressions/loop-expressions/iterator-loops.md)

[^obsolete-range-edition]: The [ObsoleteRangePattern](range-pattern-forms-and-bounds.md) syntax is semantically invalid in the 2021 edition and beyond.

Source: [`patterns`](https://doc.rust-lang.org/1.100.1/reference/patterns.html).
