import os
import hashlib

BANNER = r"""
  _____ _ _      ____  _     _      _     _ 

 |  ___(_) | ___/ ___|| |__ (_) ___| | __| |
 | |_  | | |/ _ \___ \| '_ \| |/ _ \ |/ _` |
 |  _| | | |  __/___) | | | | |  __/ | (_| |
 |_|   |_|_|\___|____/|_| |_|_|\___|_|\__,_|

      File Integrity & Extension Audit | by R3xaul
======================================================"""

DANGEROUS_EXTS = (".exe", ".bat", ".cmd", ".scr", ".vbs", ".ps1", ".js", ".msi")

def get_sha256(filepath):
    sha256 = hashlib.sha256()
    with open(filepath, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            sha256.update(chunk)
    return sha256.hexdigest()

def scan_file(filepath):
    if not os.path.isfile(filepath):
        print("[!] Hata var. Dosya bulunamadı.")
        return

    filename = os.path.basename(filepath).lower()
    parts = filename.split(".")
    ext = os.path.splitext(filename)[1]
    size_kb = round(os.path.getsize(filepath) / 1024, 2)
    file_hash = get_sha256(filepath)

    print(f"\n Dosya Adı : {os.path.basename(filepath)}")
    print(f"\n Boyutu : {size_kb} KB")
    print(f"SHA-256   : {file_hash}\n")

    if len(parts) > 2 and ext in DANGEROUS_EXTS:
        print("[Tehlikeli] Çift uzantı tespit edilmiştir. Masum görünen zararlı yazılım olabilir.")
    elif ext in DANGEROUS_EXTS:
        print("[Uyarı!] Çalıştırılabilir dosya uzantısı var. Kaynağına güvenmiyorsanız açmayın.")
    else:
        print("[Temiz] Dosya uzantısı temiz olarak gözükmekte.")

    expected_hash = input("\nKarşılaştırılacak orijinal SHA-256 (yoksa Enter'a basın): ").strip().lower()
    if expected_hash:
        if expected_hash == file_hash:
            print("[Doğrulandı] Dosya özeti birebir eşleşti. Dosya orijinal.")
        else:
            print("[Uyarı] Özetler eşleşmiyor! Dosya değiştirilmiş veya bozuk olabilir.")

def main():
    print(BANNER)
    path = input("Taranacak dosyanın yolunu girin veya sürükleyip bırakın: ").strip().strip("'\"")
    scan_file(path)

if __name__ == "__main__":
    main()
