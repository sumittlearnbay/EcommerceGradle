use pest::Parser;
use pest_derive::Parser;

#[derive(Parser)]
#[grammar = "auralang.pest"]
pub struct AuraPestParser;

// We are only trying to get it to compile, so we will return a dummy result.
// The real AST builder will be moved here later.
pub fn parse_source_file(source: &str) -> Result<(), String> {
    AuraPestParser::parse(Rule::program, source)
        .map(|_| ())
        .map_err(|e| e.to_string())
}
