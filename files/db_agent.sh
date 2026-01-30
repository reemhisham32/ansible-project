#!/bin/bash
DB_FILE="/opt/notes_app/notes.db"
BACKUP_DIR="/opt/notes_app/db_backups"
mkdir -p $BACKUP_DIR
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")
cp $DB_FILE $BACKUP_DIR/notes_$TIMESTAMP.db

