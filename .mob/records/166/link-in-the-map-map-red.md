# Card 166 map/trace RED (flag `link-in-the-map`)

Parent: 31a593b. CLI map and `avowry trace` still omit the template field. Adapter maps already fill when On (a61148e).

Command: `dotnet test tests/Avowry.Acceptance.Tests --filter FullyQualifiedName~LinkInTheMap166 --nologo --disable-build-servers`

11 tests: 8 passed, 3 failed.

Passed: existing five adapter tests; Off_cli_map_omits_the_template_field; A_map_without_a_template_field_still_traces_and_prints_no_template_line; A_record_whose_template_is_JSON_null_traces_as_an_empty_template.

Failed:

- `On_cli_map_ends_every_record_with_the_template_the_attribute_carried` — last property is still `csHash`.
- `On_trace_prints_the_template_line_for_an_avow_and_an_endpoint` — no `template <text>` line.
- `Trace_prints_the_template_text_the_map_holds` — planted `template` is ignored.
