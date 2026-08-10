import os
import shutil
from pathlib import Path

def cleanup():
    project_root = Path(os.path.dirname(os.path.abspath(__file__)))
    
    print("Bắt đầu dọn dẹp dự án...")
    
    # 1. Xóa các thư mục build của PyInstaller
    for d in ['build', 'dist']:
        dir_path = project_root / d
        if dir_path.exists() and dir_path.is_dir():
            shutil.rmtree(dir_path)
            print(f" Đã xóa thư mục: {d}/")
            
    # 2. Xóa file cấu hình .spec của PyInstaller
    spec_file = project_root / 'PhishingDetectionSuite.spec'
    if spec_file.exists():
        spec_file.unlink()
        print(f" Đã xóa file: {spec_file.name}")
        
    # 3. Dọn dẹp toàn bộ __pycache__
    cache_count = 0
    for pycache in project_root.rglob('__pycache__'):
        if pycache.is_dir():
            shutil.rmtree(pycache)
            cache_count += 1
    if cache_count > 0:
        print(f" Đã dọn dẹp {cache_count} thư mục __pycache__")
        
    print(" Hoàn tất dọn dẹp dự án!")

if __name__ == '__main__':
    cleanup()
