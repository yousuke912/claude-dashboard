#!/usr/bin/env python3
import subprocess, re, json, os
from datetime import datetime
from pathlib import Path

LOCAL_STORAGE_PATH = Path.home() / "Library/Application Support/Claude/Local Storage/leveldb"
OUTPUT_JSON = Path.home() / "claude_sync/claude_chats.json"

def extract_urls():
    ldb_files = list(LOCAL_STORAGE_PATH.glob("*.ldb")) + list(LOCAL_STORAGE_PATH.glob("*.log"))
    urls = set()
    uuid_pattern = r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}'
    for f in ldb_files:
        try:
            result = subprocess.run(["strings", str(f)], capture_output=True, text=True, timeout=10)
            for m in re.findall(uuid_pattern, result.stdout):
                urls.add(f"https://claude.ai/chat/{m}")
        except: pass
    return sorted(urls)

def sync():
    urls = extract_urls()
    data = json.loads(OUTPUT_JSON.read_text()) if OUTPUT_JSON.exists() else {"chats": []}
    existing_ids = {c["id"] for c in data["chats"]}
    added = 0
    for url in urls:
        cid = url.split("/")[-1]
        if cid not in existing_ids:
            data["chats"].append({"id": cid, "url": url, "title": "（タイトル未確認）", "project": "other", "status": "todo", "note": "", "tags": [], "updatedAt": datetime.now().strftime("%Y-%m-%d"), "source": "auto"})
            existing_ids.add(cid)
            added += 1
    data["last_updated"] = datetime.now().isoformat()
    data["total"] = len(data["chats"])
    OUTPUT_JSON.write_text(json.dumps(data, ensure_ascii=False, indent=2))
    print(f"[OK] {datetime.now().strftime('%H:%M:%S')} 総数:{len(data['chats'])}件 新規:{added}件")

sync()
