# `std::collections::linked_list::CursorMut` struct, with its methods

- Open when reading the declaration and main documentation of `CursorMut`, a cursor over a `LinkedList` with editing operations. [`std::collections::linked_list::CursorMut` struct](cursor-mut-struct.md).
- Open when a cursor walks a linked list forward or backward, past the ghost element at the ends. [`std::collections::linked_list::CursorMut`: moving with `move_next` and `move_prev`, and its position with `index`](move-next-move-prev-and-index.md).
- Open when code looks at the element under a cursor or at its neighbors without moving. [`std::collections::linked_list::CursorMut`: reading elements with `current`, `peek_next` and `peek_prev`](current-peek-next-and-peek-prev.md).
- Open when an editing cursor is borrowed for reading, as a `Cursor` or as the whole list. [`std::collections::linked_list::CursorMut`: read-only views with `as_cursor` and `as_list`](as-cursor-and-as-list.md).
- Open when one element or a whole list goes in next to the current element. [`std::collections::linked_list::CursorMut`: adding with `insert_after`, `insert_before`, `splice_after` and `splice_before`](insert-and-splice-around-the-cursor.md).
- Open when the element under the cursor leaves the list, and its node may be kept for reuse. [`std::collections::linked_list::CursorMut`: `remove_current` and `remove_current_as_list`](remove-current-and-remove-current-as-list.md).
- Open when a linked list is divided in two at the cursor. [`std::collections::linked_list::CursorMut`: cutting the list with `split_after` and `split_before`](split-after-and-split-before.md).
- Open when elements are added or removed at the ends of the list while a cursor is active. [`std::collections::linked_list::CursorMut`: `push_front`, `push_back`, `pop_front` and `pop_back` on the parent list](push-and-pop-at-both-ends.md).
- Open when the first or last element is read or changed while a cursor is active. [`std::collections::linked_list::CursorMut`: `front`, `front_mut`, `back` and `back_mut` of the parent list](front-and-back-elements.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
