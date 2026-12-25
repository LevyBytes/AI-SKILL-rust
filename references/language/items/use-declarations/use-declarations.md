# Use declarations: syntax and kinds of imports

r[items.use]

r[items.use.syntax]

```grammar,items
UseDeclaration -> `use` UseTree `;`

UseTree ->
      (SimplePath? `::`)? `*`
    | (SimplePath? `::`)? `{` (UseTree ( `,`  UseTree )* `,`?)? `}`
    | SimplePath ( `as` ( IDENTIFIER | `_` ) )?
```

r[items.use.intro]
A _use declaration_ creates one or more local name bindings synonymous with some other [path](../../names/paths/simple-paths.md). Usually a `use` declaration is used to shorten the path required to refer to a module item. These declarations may appear in [modules](../modules.md) and [blocks](../../statements-and-expressions/expressions/block-expressions/block-evaluation-and-value.md), usually at the top. A `use` declaration is also sometimes called an _import_, or, if it is public, a _re-export_.

r[items.use.forms]
Use declarations support a number of convenient shortcuts:

r[items.use.forms-multiple]

* Simultaneously binding a list of paths with a common prefix, using the brace syntax `use a::b::{c, d, e::f, g::h::i};`

r[items.use.forms-self]

* Simultaneously binding a list of paths with a common prefix and their common parent module, using the `self` keyword, such as `use a::b::{self, c, d::e};`

r[items.use.forms-as]

* Rebinding the target name as a new local name, using the syntax `use p::q::r as x;`. This can also be used with the last two features: `use a::b::{self as ab, c as abc}`.

r[items.use.forms-glob]

* Binding all paths matching a given prefix, using the asterisk wildcard syntax `use a::b::*;`.

r[items.use.forms-nesting]

* Nesting groups of the previous features multiple times, such as `use a::b::{self as ab, c, d::{*, e::f}};`

An example of `use` declarations:

```rust
use std::collections::hash_map::{self, HashMap};

fn foo<T>(_: T){}
fn bar(map1: HashMap<String, usize>, map2: hash_map::HashMap<String, usize>){}

fn main() {
    // use declarations can also exist inside of functions
    use std::option::Option::{Some, None};

    // Equivalent to 'foo(vec![std::option::Option::Some(1.0f64),
    // std::option::Option::None]);'
    foo(vec![Some(1.0f64), None]);

    // Both `hash_map` and `HashMap` are in scope.
    let map1 = HashMap::new();
    let map2 = hash_map::HashMap::new();
    bar(map1, map2);
}
```

Source: [`use-declarations`](https://doc.rust-lang.org/1.100.1/reference/items/use-declarations.html).
