#![forbid(unsafe_code)]
//! Offline entry point: one UTF-8 source on stdin, no file discovery or plugins.
mod detect_text;
mod profiler;
mod regex_matchers;
mod util;

use serde_json::json;
use std::io::{self, Read};

fn main() -> Result<(), &'static str> {
    let args: Vec<_> = std::env::args().skip(1).collect();
    match args.iter().map(String::as_str).collect::<Vec<_>>().as_slice() {
        ["--version"] => println!("impeccable-offline {}", env!("CARGO_PKG_VERSION")),
        ["rules"] => println!("{}", json!(detect_text::regex_engine_rule_ids(true))),
        ["detect", "--json", ext] if matches!(*ext,
            "css" | "scss" | "sass" | "less" | "html" | "htm" | "vue" | "svelte" |
            "astro" | "js" | "jsx" | "ts" | "tsx" | "mjs" | "cjs") => {
            const LIMIT: u64 = 512 * 1024;
            let mut text = String::new();
            io::stdin().take(LIMIT + 1).read_to_string(&mut text)
                .map_err(|_| "expected UTF-8 source")?;
            if text.is_empty() || text.len() > LIMIT as usize || text.contains('\0') {
                return Err("expected nonempty text up to 512 KiB");
            }
            let findings = detect_text::detect_text(&text, &format!("input.{ext}"), &Default::default());
            let rows: Vec<_> = findings.iter().map(|f| json!({
                "rule": f.antipattern, "line": f.line, "severity": f.severity
            })).collect();
            println!("{}", json!({"engine": "text", "findings": rows}));
        }
        _ => return Err("usage: impeccable-offline --version | rules | detect --json EXT < source"),
    }
    Ok(())
}
