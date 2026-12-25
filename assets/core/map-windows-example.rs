#![feature(iter_map_windows)]

#[derive(Default)]
struct NonFusedIterator {
    state: i32,
}

impl Iterator for NonFusedIterator {
    type Item = i32;

    fn next(&mut self) -> Option<i32> {
        let val = self.state;
        self.state = self.state + 1;

        // Skip every 5th number
        if (val + 1) % 5 == 0 {
            None
        } else {
            Some(val)
        }
    }
}


let mut iter = NonFusedIterator::default();

assert_eq!(iter.next(), Some(0));
assert_eq!(iter.next(), Some(1));
assert_eq!(iter.next(), Some(2));
assert_eq!(iter.next(), Some(3));
assert_eq!(iter.next(), None);
assert_eq!(iter.next(), Some(5));
assert_eq!(iter.next(), Some(6));
assert_eq!(iter.next(), Some(7));
assert_eq!(iter.next(), Some(8));
assert_eq!(iter.next(), None);
assert_eq!(iter.next(), Some(10));
assert_eq!(iter.next(), Some(11));

let mut iter = NonFusedIterator::default()
    .map_windows(|arr: &[_; 2]| *arr);

assert_eq!(iter.next(), Some([0, 1]));
assert_eq!(iter.next(), Some([1, 2]));
assert_eq!(iter.next(), Some([2, 3]));
assert_eq!(iter.next(), None);

assert_eq!(iter.next(), Some([5, 6]));
assert_eq!(iter.next(), Some([6, 7]));
assert_eq!(iter.next(), Some([7, 8]));
assert_eq!(iter.next(), None);

assert_eq!(iter.next(), Some([10, 11]));
assert_eq!(iter.next(), Some([11, 12]));
assert_eq!(iter.next(), Some([12, 13]));
assert_eq!(iter.next(), None);
