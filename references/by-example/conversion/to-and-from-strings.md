# To and from Strings: `ToString`, `Display`, `parse` and `FromStr`

## Converting to String

To convert any type to a `String` is as simple as implementing the [`ToString`](../../alloc/string/to-string-trait.md)
trait for the type. Rather than doing so directly, you should implement the
[`fmt::Display`](../../core/fmt/display-trait.md) trait which automatically provides [`ToString`](../../alloc/string/to-string-trait.md) and
also allows printing the type as discussed in the section on [`print!`](../hello-world/formatted-print.md).

```rust,editable
use std::fmt;

struct Circle {
    radius: i32
}

impl fmt::Display for Circle {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        write!(f, "Circle of radius {}", self.radius)
    }
}

fn main() {
    let circle = Circle { radius: 6 };
    println!("{}", circle.to_string());
}
```

## Parsing a String

It's useful to convert strings into many types, but one of the more common string
operations is to convert them from string to number. The idiomatic approach to
this is to use the [`parse`](../../core/primitive-types/str-type/parse.md) function and either to arrange for type inference or
to specify the type to parse using the 'turbofish' syntax. Both alternatives are
shown in the following example.

This will convert the string into the type specified as long as the [`FromStr`](../../core/str/from-str-trait.md)
trait is implemented for that type. This is implemented for numerous types
within the standard library.

```rust,editable
fn main() {
    let parsed: i32 = "5".parse().unwrap();
    let turbo_parsed = "10".parse::<i32>().unwrap();

    let sum = parsed + turbo_parsed;
    println!("Sum: {:?}", sum);
}
```

To obtain this functionality on a user defined type simply implement the
[`FromStr`](../../core/str/from-str-trait.md) trait for that type.

```rust,editable
use std::num::ParseIntError;
use std::str::FromStr;

#[derive(Debug)]
struct Circle {
    radius: i32,
}

impl FromStr for Circle {
    type Err = ParseIntError;
    fn from_str(s: &str) -> Result<Self, Self::Err> {
        match s.trim().parse() {
            Ok(num) => Ok(Circle{ radius: num }),
            Err(e) => Err(e),
        }
    }
}

fn main() {
    let radius = "    3 ";
    let circle: Circle = radius.parse().unwrap();
    println!("{:?}", circle);
}
```

Source: [`string`](https://doc.rust-lang.org/1.100.1/rust-by-example/conversion/string.html).
