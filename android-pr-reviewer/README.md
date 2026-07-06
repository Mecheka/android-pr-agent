# Android PR Reviewer

คู่มือนี้อธิบายวิธีติดตั้งและเตรียมใช้งาน `android-pr-reviewer` สำหรับ agent runtime ใดก็ได้ ไม่จำเป็นต้องเป็น Codex เท่านั้น

`android-pr-reviewer` เป็น skill สำหรับ review Bitbucket pull request ของ Android Native Kotlin project โดยเน้น Clean Architecture, MVVM/MVI, modular boundaries, coroutine correctness, lifecycle, performance, bug risk, naming, และ production readiness

## สิ่งที่ต้องมี

- Python 3
- Agent runtime ที่รองรับ skill folder แบบมี `SKILL.md`
- Bitbucket credential สำหรับ repo ที่ต้องการ review
- ไฟล์ skill นี้พร้อมโฟลเดอร์ย่อย `rules/`, `references/`, `scripts/`, และ `agents/`

## ติดตั้ง skill

นำโฟลเดอร์ต่อไปนี้ไปไว้ในตำแหน่ง skills ของ agent runtime ที่คุณใช้ หรือ register ตามวิธีของ runtime นั้น:

- `android-pr-reviewer/`
- `.agents/skills/setup-android-pr-reviewer/`

แต่ละ agent runtime อาจมีวิธีค้นหา, register, หรือเรียก skill แตกต่างกัน ให้ยึดเอกสารของ runtime นั้นเป็นหลัก ส่วน Codex เป็นเพียงตัวอย่างหนึ่งของ runtime ที่อ่าน skill จากโฟลเดอร์ได้

## เตรียมไฟล์ .env

แนะนำให้เรียก skill setup ก่อนใช้งานครั้งแรก:

```text
Use $setup-android-pr-reviewer to prepare the Android PR reviewer .env file.
```

setup skill จะทำแค่เรื่องเดียว:

- ถ้าไม่มี `android-pr-reviewer/.env` จะสร้างจาก `android-pr-reviewer/.env.example`
- ถ้ามี `android-pr-reviewer/.env` อยู่แล้ว จะไม่เขียนทับ
- จะไม่ใส่ token, username, app password, workspace, repo slug, หรือค่า secret ใด ๆ แทนคุณ

หลังจากนั้นให้แก้ `android-pr-reviewer/.env` ด้วยตัวเอง

## ค่าใน .env

สำหรับ Bitbucket Cloud แบบ token:

```dotenv
BITBUCKET_WORKSPACE=your-workspace
BITBUCKET_REPO_SLUG=your-repo
BITBUCKET_TOKEN=your-api-token
```

สำหรับ Bitbucket Cloud แบบ basic auth:

```dotenv
BITBUCKET_WORKSPACE=your-workspace
BITBUCKET_REPO_SLUG=your-repo
BITBUCKET_USERNAME=your-username
BITBUCKET_APP_PASSWORD=your-app-password
```

สำหรับ Bitbucket Server หรือ Data Center:

```dotenv
BITBUCKET_BASE_URL=https://bitbucket.example.com
BITBUCKET_PROJECT=PROJECTKEY
BITBUCKET_REPO_SLUG=your-repo
BITBUCKET_TOKEN=your-server-token
```

อย่า commit ไฟล์ `.env` หรือ token จริงเข้า repository

## ตรวจสอบ script

รันคำสั่งเหล่านี้จาก repo root:

```bash
python3 -m py_compile android-pr-reviewer/scripts/*.py
python3 android-pr-reviewer/scripts/fetch_bitbucket_pr.py --help
python3 android-pr-reviewer/scripts/post_bitbucket_comment.py --help
```

ถ้ารัน script จาก repo root ให้ระบุ env file ด้วย:

```bash
python3 android-pr-reviewer/scripts/fetch_bitbucket_pr.py --env-file android-pr-reviewer/.env --pr 123 --out /tmp/android-pr-reviewer-pr-123
```

หรือเข้าไปที่โฟลเดอร์ skill ก่อนเพื่อใช้ค่า default `.env`:

```bash
cd android-pr-reviewer
python3 scripts/fetch_bitbucket_pr.py --pr 123 --out /tmp/android-pr-reviewer-pr-123
```

## ใช้งาน reviewer

ให้เรียก `android-pr-reviewer` เมื่อมี PR number, diff, changed files, หรือ Bitbucket PR ที่ต้อง review ตัวอย่าง prompt:

```text
Use $android-pr-reviewer to review Bitbucket PR 123.
```

โดย default reviewer ต้อง review และตอบเป็นรายงานภาษาไทยเท่านั้น ห้าม post comment ไปที่ Bitbucket เว้นแต่ user ขอชัดเจนว่าต้องการให้ post

ถ้าต้องการ post comment ให้สั่งอย่างชัดเจน เช่น:

```text
Use $android-pr-reviewer to review Bitbucket PR 123 and post the review comments.
```

เมื่อมีคำสั่ง post ชัดเจนแล้ว reviewer จะใช้ script posting ตาม rule ของ skill และต้อง surface posting failure ในรายงานสรุป

## ขอบเขตสำคัญ

- Reviewer ไม่แก้ code ใน PR
- Reviewer ไม่ approve, decline, merge, หรือเปลี่ยนสถานะ PR
- Reviewer ไม่สร้าง finding ถ้าไม่มี rule evidence จาก rule file ที่โหลดแล้ว
- Reviewer ไม่แสดง Rule ID ใน output ที่ user เห็นหรือ comment ที่ post
- Reviewer สร้าง inline comment เฉพาะบรรทัดที่อยู่ใน reviewed PR diff เท่านั้น
