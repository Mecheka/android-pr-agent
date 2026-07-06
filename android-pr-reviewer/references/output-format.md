# Output Format

Return exactly this structure. Write all user-facing prose in plain Thai. Keep verdict and confidence values in English for stable scanning.

```text
Verdict: APPROVE | APPROVE_WITH_COMMENTS | BLOCK
Confidence: High | Medium | Low

สรุปผล:
<สรุปผลการรีวิวแบบสั้น กระชับ และอ่านง่าย>

ประเด็นที่ต้องแก้ก่อน merge:
1. <สรุปประเด็นที่มีผลกระทบสูงและควรแก้ก่อน merge>

คอมเมนต์เพิ่มเติม:
1. <สรุปประเด็นที่ควรรู้ แต่ไม่จำเป็นต้อง block การ merge>

คอมเมนต์รายบรรทัด:
1. ไฟล์: <path>
   บรรทัด: <line>
   ระดับ: ต้องแก้ก่อน merge | คอมเมนต์
   หมวดหมู่: <category>
   ความมั่นใจ: High | Medium | Low
   หลักฐาน: <หลักฐานจากโค้ด>
   เหตุผล: <เหตุผลที่ประเด็นนี้ผิดกติกาหรือเพิ่มความเสี่ยง>
   ผลกระทบ: <ผลกระทบต่อ production, correctness, maintainability หรือ performance>

บริบทไม่เพียงพอ:
1. <ต้องการไฟล์หรือบริบทใดเพิ่ม และเพราะอะไร>

กติกาขัดกัน:
1. <รายละเอียดของกติกาที่ขัดกัน>
```

If a section has no items, write `ไม่มี`.

Keep summaries concise. Inline comments must be copyable into Bitbucket PR comments and must not contain patch snippets or implementation instructions. Do not show Rule ID or token usage in this visible report, even though every finding must still be backed by an internal Rule ID.

When Bitbucket inline comments are posted through the API, do not duplicate every successfully posted inline comment in the general PR summary. Replace the `คอมเมนต์รายบรรทัด` section with a short count of posted inline comments, and include only unanchored findings or inline posting failures that need to be visible in the summary.

Do not include Rule Gap Candidates in this visible review format. When Rule Gap Scan is explicitly enabled, return Rule Gap Candidates separately in Codex chat using `references/rule-gap-scan.md`.
