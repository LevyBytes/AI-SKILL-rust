# Updating a String: Appending with `push_str` or `push`

## Updating a String

A `String` can grow in size and its contents can change, just like the contents
of a `Vec<T>`, if you push more data into it. In addition, you can conveniently
use the `+` operator or the `format!` macro to concatenate `String` values.

## Appending with `push_str` or `push`

We can grow a `String` by using the `push_str` method to append a string slice,
as shown in Listing 8-15.

```rust
# fn main() {
    let mut s = String::from("foo");
    s.push_str("bar");
# }
```

Listing 8-15: Appending a string slice to a `String` using the `push_str` method

After these two lines, `s` will contain `foobar`. The `push_str` method takes a
string slice because we don’t necessarily want to take ownership of the
parameter. For example, in the code in Listing 8-16, we want to be able to use
`s2` after appending its contents to `s1`.

```rust
# fn main() {
    let mut s1 = String::from("foo");
    let s2 = "bar";
    s1.push_str(s2);
    println!("s2 is {s2}");
# }
```

Listing 8-16: Using a string slice after appending its contents to a `String`

If the `push_str` method took ownership of `s2`, we wouldn’t be able to print
its value on the last line. However, this code works as we’d expect!

The `push` method takes a single character as a parameter and adds it to the
`String`. Listing 8-17 adds the letter _l_ to a `String` using the `push`
method.

```rust
# fn main() {
    let mut s = String::from("lo");
    s.push('l');
# }
```

Listing 8-17: Adding one character to a `String` value using `push`

As a result, `s` will contain `lol`.

Source: [`ch08-02`](https://doc.rust-lang.org/1.100.1/book/ch08-02-strings.html#updating-a-string).
