---
name: setup-android-pr-reviewer
description: Prepare the Android PR reviewer skill for first use in any agent runtime. Use when a user asks to set up, initialize, onboard, or create the local .env file for android-pr-reviewer. This skill only creates android-pr-reviewer/.env from android-pr-reviewer/.env.example when the .env file is missing; it must never fill in credentials, overwrite an existing .env, fetch PR data, post Bitbucket comments, or run the reviewer.
---

# Setup Android PR Reviewer

เตรียมไฟล์ local configuration สำหรับ `android-pr-reviewer` ให้พร้อมใช้งานใน agent runtime ใดก็ได้ โดยทำแค่ scaffold ไฟล์ `.env` จาก template เท่านั้น

## ขอบเขต

- ทำได้: สร้าง `android-pr-reviewer/.env` จาก `android-pr-reviewer/.env.example` เมื่อยังไม่มีไฟล์ `.env`
- ห้ามทำ: overwrite `android-pr-reviewer/.env` ที่มีอยู่แล้ว
- ห้ามทำ: ใส่ workspace, repo slug, token, username, app password, base URL, หรือ credential ใด ๆ แทน user
- ห้ามทำ: fetch PR, review PR, post comment, หรือเรียก script posting
- ห้ามแสดงค่า secret จาก `.env` ถ้าไฟล์มีอยู่แล้ว

## Workflow

1. ตรวจว่ากำลังทำงานจาก repo root ที่มี `android-pr-reviewer/SKILL.md`
2. ตรวจว่ามี `android-pr-reviewer/.env.example`
3. ตรวจว่ามี `android-pr-reviewer/.env` แล้วหรือยัง
4. ถ้ามี `.env` แล้ว ให้หยุดโดยไม่แก้ไฟล์ และบอก user ว่าไฟล์พร้อมให้แก้ค่าเองแล้ว
5. ถ้ายังไม่มี `.env` ให้สร้างจาก `.env.example` โดยคง placeholder เดิมไว้
6. บอก user ให้เปิด `android-pr-reviewer/.env` แล้วใส่ค่าจริงเอง
7. แนะนำ validation command ที่ปลอดภัย:

```bash
python3 -m py_compile android-pr-reviewer/scripts/*.py
python3 android-pr-reviewer/scripts/fetch_bitbucket_pr.py --help
python3 android-pr-reviewer/scripts/post_bitbucket_comment.py --help
```

## Expected Output

ตอบสั้น ๆ เป็นภาษาไทย ระบุอย่างใดอย่างหนึ่ง:

- สร้าง `android-pr-reviewer/.env` แล้ว และ user ต้องใส่ credentials เอง
- พบ `android-pr-reviewer/.env` อยู่แล้ว จึงไม่แก้ไขหรือเขียนทับ
- setup ไม่สำเร็จเพราะขาด `android-pr-reviewer/.env.example` หรือไม่ได้อยู่ใน repo ที่ถูกต้อง

ถ้าต้องอ้างถึงไฟล์ ให้ใช้ path ชัดเจนและห้ามพิมพ์ค่า secret จาก `.env`
