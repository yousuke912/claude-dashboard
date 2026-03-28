# 🗂️ Claude Dashboard

**Claudeのチャット履歴を自動収集して進捗管理できるローカルダッシュボード**

## 🚀 インストール（1行コピペ）
```bash
cd ~/claude_sync

# install.shを直接生成
curl -s https://raw.githubusercontent.com/yousuke912/claude-dashboard/main/install.sh -o install.sh 2>/dev/null || cat > install.sh << 'INSTALLEOF'
#!/bin/bash
set -e
REPO="https://raw.githubusercontent.com/yousuke912/claude-dashboard/main"
INSTALL_DIR="$HOME/claude_sync"
PYTHON=$(which python3)
PORT=8082
PLIST_SYNC="$HOME/Library/LaunchAgents/com.kishuu.claude-chat-sync.plist"
PLIST_SERVER="$HOME/Library/LaunchAgents/com.kishuu.dashboard-server.plist"

echo "🗂️  Claude Dashboard セットアップ開始"
mkdir -p "$INSTALL_DIR"
echo "📥 ファイルをダウンロード中..."
curl -s "$REPO/sync_claude_chats.py" -o "$INSTALL_DIR/sync_claude_chats.py"
curl -s "$REPO/dashboard.html" -o "$INSTALL_DIR/dashboard.html"

for plist in "$PLIST_SYNC" "$PLIST_SERVER"; do
  [ -f "$plist" ] && launchctl unload "$plist" 2>/dev/null; rm -f "$plist"
done

cat > "$PLIST_SYNC" << PLIST
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
<key>Label</key><string>com.kishuu.claude-chat-sync</string>
<key>ProgramArguments</key><array><string>$PYTHON</string><string>$INSTALL_DIR/sync_claude_chats.py</string></array>
<key>StartInterval</key><integer>300</integer>
<key>RunAtLoad</key><true/>
<key>StandardOutPath</key><string>$INSTALL_DIR/sync.log</string>
<key>StandardErrorPath</key><string>$INSTALL_DIR/sync_error.log</string>
</dict></plist>
PLIST

cat > "$PLIST_SERVER" << PLIST
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
<key>Label</key><string>com.kishuu.dashboard-server</string>
<key>ProgramArguments</key><array><string>$PYTHON</string><string>-m</string><string>http.server</string><string>$PORT</string></array>
<key>WorkingDirectory</key><string>$INSTALL_DIR</string>
<key>RunAtLoad</key><true/><key>KeepAlive</key><true/>
<key>StandardOutPath</key><string>$INSTALL_DIR/server.log</string>
<key>StandardErrorPath</key><string>$INSTALL_DIR/server_error.log</string>
</dict></plist>
PLIST

launchctl load "$PLIST_SYNC"
launchctl load "$PLIST_SERVER"
python3 "$INSTALL_DIR/sync_claude_chats.py"
echo "✅ 完了！ http://localhost:$PORT/dashboard.html"
open "http://localhost:$PORT/dashboard.html" 2>/dev/null || true
INSTALLEOF

# README.mdを直接生成
cat > README.md << 'READMEEOF'
# 🗂️ Claude Dashboard

**Claudeのチャット履歴を自動収集して進捗管理できるローカルダッシュボード**

## 🚀 インストール（1行コピペ）
```bash
bash <(curl -s https://raw.githubusercontent.com/yousuke912/claude-dashboard/main/install.sh)
```

## ✨ できること
- 🔄 5分ごとにチャットURLを自動収集
- 📊 プロジェクト別・ステータス別に整理
- 📈 完了率・マイルストーン・次のアクションを可視化
- 🚀 Mac再起動後も自動起動

## 📋 動作環境
- macOS
- Python 3.8以上
- Claudeデスクトップアプリ

## ❓ アンインストール
```bash
launchctl unload ~/Library/LaunchAgents/com.kishuu.claude-chat-sync.plist
launchctl unload ~/Library/LaunchAgents/com.kishuu.dashboard-server.plist
rm -rf ~/claude_sync
rm ~/Library/LaunchAgents/com.kishuu.claude-chat-sync.plist
rm ~/Library/LaunchAgents/com.kishuu.dashboard-server.plist
```

## 🛠️ 作者
**キッシュ（森山陽介）** / 株式会社おもせか
