# `Peekable::next_if_map`: parsing digits and merging nodes

## Examples

 Parse the leading decimal number from an iterator of characters.

 ```rust
 let mut iter = "125 GOTO 10".chars().peekable();
 let mut line_num = 0_u32;
 while let Some(digit) = iter.next_if_map(|c| c.to_digit(10).ok_or(c)) {
     line_num = line_num * 10 + digit;
 }
 assert_eq!(line_num, 125);
 assert_eq!(iter.collect::<String>(), " GOTO 10");
 ```

 Matching custom types.

 ```rust

 #[derive(Debug, PartialEq, Eq)]
 enum Node {
     Comment(String),
     Red(String),
     Green(String),
     Blue(String),
 }

 /// Combines all consecutive `Comment` nodes into a single one.
 fn combine_comments(nodes: Vec<Node>) -> Vec<Node> {
     let mut result = Vec::with_capacity(nodes.len());
     let mut iter = nodes.into_iter().peekable();
     let mut comment_text = None::<String>;
     loop {
         // Typically the closure in .next_if_map() matches on the input,
         //  extracts the desired pattern into an `Ok`,
         //  and puts the rest into an `Err`.
         while let Some(text) = iter.next_if_map(|node| match node {
             Node::Comment(text) => Ok(text),
             other => Err(other),
         }) {
             comment_text.get_or_insert_default().push_str(&text);
         }

         if let Some(text) = comment_text.take() {
             result.push(Node::Comment(text));
         }
         if let Some(node) = iter.next() {
             result.push(node);
         } else {
             break;
         }
     }
     result
 }
# assert_eq!( // hiding the test to avoid cluttering the documentation.
#     combine_comments(vec![
#         Node::Comment("The".to_owned()),
#         Node::Comment("Quick".to_owned()),
#         Node::Comment("Brown".to_owned()),
#         Node::Red("Fox".to_owned()),
#         Node::Green("Jumped".to_owned()),
#         Node::Comment("Over".to_owned()),
#         Node::Blue("The".to_owned()),
#         Node::Comment("Lazy".to_owned()),
#         Node::Comment("Dog".to_owned()),
#     ]),
#     vec![
#         Node::Comment("TheQuickBrown".to_owned()),
#         Node::Red("Fox".to_owned()),
#         Node::Green("Jumped".to_owned()),
#         Node::Comment("Over".to_owned()),
#         Node::Blue("The".to_owned()),
#         Node::Comment("LazyDog".to_owned()),
#     ],
# )
 ```

Source: [`peekable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/adapters/peekable.rs#L410).
