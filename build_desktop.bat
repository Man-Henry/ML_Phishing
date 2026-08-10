@echo off
echo Building Phishing Detection Suite Desktop App (Single Executable)...
.\.venv\Scripts\pyinstaller.exe --clean --noconfirm --onefile --windowed --name "PhishingDetectionSuite" --add-data "src;src" --add-data "apps;apps" --add-data "resources;resources" --add-data "data;data" --hidden-import PyQt6.QtCore --hidden-import PyQt6.QtGui --hidden-import PyQt6.QtWidgets --hidden-import PyQt6.QtCharts --hidden-import keyring --hidden-import keyring.backends.Windows run_desktop.py

echo Copying config files to dist directory...
xcopy /E /I /Y "config" "dist\config"

echo Build complete! The executable and config folder are located in the dist folder.
pause
