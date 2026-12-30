# Write your own provision files

Use this format for an internal policy, a rule you already have or a source
marked `user-files` in the [source list](sources.md). A provision is one rule
or section you want to cite.

## Try one rule

Create a folder named `my-folder`. Save the following fictional example as
`my-folder/p.md` in UTF-8, including both lines of three dashes.

```markdown
---
jurisdiction: XX
regulator: Example Bank
instrument: Branch Operations Manual
provision_id: BOM 4.2
title: Registering a returned key
source_url: https://example.org/operations/4-2
source_licence: Fictional training example
retrieved_at: "2026-01-15"
language: en
translation: false
---
The branch manager must record the return of each key in the branch register.
The entry must include the date and the name of the person who returned the key.
```

The first seven fields are required. Replace them with the details of your
source. Change `XX` to the uppercase code for your jurisdiction, such as
`US` or `UK`. Put the rule text below the second `---`. Use one provision
per Markdown file and a different `provision_id` for each one, even in
subfolders. regllm skips files named `README.md`.

You can omit `retrieved_at` (when you obtained the text), `language` (a
two-letter code) and `translation` (`true` for a translation, `false` for the
original). Leave out `position` unless the source permits reuse. The default,
`user-files`, is the most restrictive [position](legal-positions.md).

## Build and check

From the directory containing `my-folder`, run these commands or ask your
coding assistant to run them there.

```sh
regllm build my-folder -o out
regllm validate out
regllm stats out
```

The first command creates records in `out`. The second checks them against
your provision. The third shows how many records you have and their positions.

## If the build stops

| Message | What to check |
| --- | --- |
| Missing required fields | Check the first seven names and values, especially the spelling of `source_licence`. |
| Duplicate `provision_id` | Look at the two file paths in the error. Remove the extra copy or give distinct rules distinct IDs. |
| Front matter is never closed | Put the second `---` on a line by itself before the rule text. |
| No records were generated | Check for complete sentences. For a requirement, look for an obligation word such as “must” or “shall” in the source. |
