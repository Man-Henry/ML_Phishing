import sys
from pathlib import Path
import nltk

# Add src and root to path
sys.path.insert(0, str(Path(__file__).parent / "src"))
sys.path.insert(0, str(Path(__file__).parent))

from apps.desktop.main import main

if __name__ == "__main__":
    main()
