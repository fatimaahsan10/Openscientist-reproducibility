import time
import urllib.request
from pathlib import Path

FILES = {
    "GSE47552_series_matrix.txt.gz":
        "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE47nnn/GSE47552/matrix/"
        "GSE47552_series_matrix.txt.gz",
    "GSE6477_series_matrix.txt.gz":
        "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE6nnn/GSE6477/matrix/"
        "GSE6477_series_matrix.txt.gz",
}

out = Path(__file__).resolve().parent.parent / "data"
out.mkdir(exist_ok=True)

for name, url in FILES.items():
    dest = out / name
    if dest.exists():
        print(f"already have {name} ({dest.stat().st_size/1e6:.1f} MB)")
        continue
    print(f"downloading {name} ...")
    urllib.request.urlretrieve(url, dest)
    print(f"  saved {dest.stat().st_size/1e6:.1f} MB")
    time.sleep(1)

print("\nDone. Expect roughly 13 MB for GSE47552 and 9 MB for GSE6477.")
