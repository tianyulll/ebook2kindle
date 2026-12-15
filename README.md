# ebook2kindle

Convert plain-text books to Kindle-ready EPUB files, then optionally send them to a Kindle address.

[中文使用指南](docs/USAGE.zh-CN.md) · [Downloads / 下载](https://github.com/tianyulll/ebook2kindle/releases)

## Features

- Converts TXT files to EPUB and accepts existing EPUBs for delivery.
- Detects source encoding, language, and Chinese or English chapter headings.
- Supports batch drag-and-drop, queue management, and per-file progress.
- Provides adjustable paragraph indentation and spacing.
- Creates readable Kindle covers in three selectable styles using the detected title and author.
- Sends completed books through secure SMTP with per-book delivery status.
- Uses a native rounded Qt interface with background processing.

适配中文小说的 TXT 转 EPUB 工具，支持章节提取、段落排版和可选的 Kindle 邮件发送。

## Install

Download `ebook2kindle-v1.0.1-macos-arm64.zip` from [GitHub Releases](https://github.com/tianyulll/ebook2kindle/releases), extract it, and move `ebook2kindle.app` to Applications. The packaged build is for **Apple Silicon (arm64), macOS 13 or later**.

The app is not Developer ID signed or notarized. If macOS blocks it, follow [Apple's instructions for opening an app from an unknown developer](https://support.apple.com/guide/mac-help/mh40616/mac) only after verifying the download's source. Release assets include a SHA-256 checksum.

To run or build from source with Python 3.12:

```bash
conda create -n ebook python=3.12 pip
conda activate ebook
python -m pip install -r requirements.txt
python main.py
# Build a macOS app:
PROJECT_PYTHON="$(command -v python)" ./build.sh
```

The build creates `dist/ebook2kindle.app` and `dist/ebook2kindle.zip`.
Generated builds are distributed as release attachments, not committed to Git.

## Use

Drag TXT or EPUB files into the drop area, review them in the compact, scrollable queue, then choose **Convert books**. Enable **Send after conversion** when you also want to deliver successful conversions.

Converted EPUBs are saved beside the source TXT. Existing files are preserved; when a name is already taken, the app uses a numbered name such as `book (1).epub`.

Under **Book styling**, choose **Circle**, **Orbital**, or **Botanical** as the cover style. **Orbital** is the default. The app saves your choice and applies it to every TXT converted in the batch. It generates covers offline and uses the detected title and author to keep the color palette and layout details consistent across conversions. Covers use a light background and dark text for readability on grayscale Kindle screens and support both English and Chinese metadata. Existing EPUBs keep their original covers.

Chapter detection keeps a chapter-like line and its text in the surrounding section when fewer than 40 non-whitespace characters follow it before the next chapter-like line or the end of the file. This keeps short mentions and inline labels out of the table of contents.

For Kindle delivery:

1. Add the sender address to Amazon's approved personal document email list.
2. Enter the Kindle destination address in Settings.
3. For Gmail, use an app-specific password rather than the account password. Passwords are stored in the operating-system credential store.

The delivery sidebar also links to [Amazon's official Send to Kindle website](https://www.amazon.com/sendtokindle) for browser-based uploads.

Existing EPUBs also go through **Convert books** to prepare the queue; their contents are not converted or restyled. Then use **Send to Kindle**, or enable **Send after conversion** beforehand. A **Submitted** status means the mail provider accepted the message, not that it has appeared on the Kindle. Manually sending again submits all prepared books again.

Conversion happens locally. Sending uploads the EPUB through your configured mail provider to the destination address. Save TXT files in a writable folder on a filesystem with hard-link support, such as APFS. Live SMTP delivery and installation on a clean Mac account remain unverified.

## Project documentation

- [Development and agent handoff notes](README_DEV.md)
- [Changelog](CHANGELOG.md)
- [中文使用指南](docs/USAGE.zh-CN.md)
- [Release procedure](docs/RELEASING.md)
