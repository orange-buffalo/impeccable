//! Modified for offline use: keep only regex and line helpers, no filesystem I/O.
pub const D: &str = "[0-9]";
pub const W: &str = "[A-Za-z0-9_]";
pub const B: &str = r"(?-u:\b)";
pub const ANY: &str = "(?s:.)";
pub const WS: &str = impeccable_core::js::WS;
pub const WS_CHARS: &str = impeccable_core::js::WS_CHARS;

macro_rules! re {
    ($name:ident, $pat:expr) => {
        static $name: once_cell::sync::Lazy<regex::Regex> =
            once_cell::sync::Lazy::new(|| regex::Regex::new(&$pat).expect(stringify!($name)));
    };
}
pub(crate) use re;

pub fn line_of_offset(text: &str, index: usize) -> usize {
    text.as_bytes()[..index.min(text.len())].iter().filter(|b| **b == b'\n').count() + 1
}
