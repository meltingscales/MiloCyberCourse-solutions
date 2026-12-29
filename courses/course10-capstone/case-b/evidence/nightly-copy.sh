#!/bin/bash
# The nightly copy of REC01. Runs on REMOTE01, every night at 02:00 (local time). Femi, 2023
SOURCE="//192.168.20.10/records-old"
TARGET="/mnt/backup/records"
COPY_USER="copyjob"
COPY_PASS="Harbour-Oak-77"        # later: move this to a safe place
copy-tool --user "$COPY_USER" --password "$COPY_PASS" "$SOURCE" "$TARGET"
