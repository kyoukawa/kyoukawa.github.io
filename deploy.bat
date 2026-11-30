@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo === 提交并推送 ===
git add -A
git -c user.name="kyoukawa" -c user.email="kyoukawa@users.noreply.github.com" commit -m "post: %date% %time%"
git push origin main
echo.
echo 推送完成。GitHub Pages 大约 1 分钟后自动重建。
pause
