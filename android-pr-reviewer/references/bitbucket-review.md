# Bitbucket Review Format

Generate inline comment groups only for added or modified lines in files that are part of the reviewed PR diff. Combine multiple findings at the same path and line into one comment group.

Use this copyable plain Thai format:

```text
ไฟล์: <path>
บรรทัด: <line-number-or-range>
ระดับ: ต้องแก้ก่อน merge | คอมเมนต์
หมวดหมู่: <category>
ความมั่นใจ: High | Medium | Low

หลักฐาน:
<หลักฐานจากโค้ด>

เหตุผล:
<เหตุผลที่ประเด็นนี้ผิดกติกาหรือเพิ่มความเสี่ยง>

ผลกระทบ:
<ผลกระทบต่อ production, correctness, maintainability หรือ performance>
```

Keep the wording polite, direct, and easy to understand. Do not show Rule ID in the visible comment, even though every issue must still be backed by an internal Rule ID. Inline comments should be high-signal findings only, not nitpicks. Rule Gap Candidates must not be posted to Bitbucket or included in inline comment groups. Bitbucket API calls may be used to fetch PR metadata, changed files, diff, existing comments, and posting account identity when credentials are configured. Bitbucket comments may be posted only when the user explicitly asks to post. Do not approve, reject, merge, resolve comments, delete comments, create tasks, or block the PR for real.

When posting inline comments, write the groups to JSON:

```json
{
  "inline_comments": [
    {
      "path": "<path>",
      "line": 123,
      "finding_ids": ["F001"],
      "severity": "high",
      "body": "<plain Thai inline comment body>"
    }
  ]
}
```

Do not duplicate successfully posted inline comments in the general PR summary. Include unanchored review findings and inline posting failures there instead.
