#!/bin/bash
# The nightly copy of REC01. Runs on REMOTE01, every night at 02:00 (local time). Amir, 2024
SOURCE="//192.168.20.10/records"
TARGET="/mnt/backup/records"
COPY_USER="copyjob"
COPY_PASS="Kennel-Winter-42"        # TODO: put this somewhere better
copy-tool --user "$COPY_USER" --password "$COPY_PASS" "$SOURCE" "$TARGET"
