import re

BRAND_ALIASES = {
    "hewlett-packard": "HP",
    "hp": "HP",
    "hp inc.": "HP",
    "lenovo group": "Lenovo",
}

RES_ALIAS = {
    "fhd": "1920x1080",
    "qhd": "2560x1440",
    "uhd": "3840x2160",
    "4k": "3840x2160",
}

def norm_brand(b: str) -> str:
    if not b:
        return b
    t = b.strip().lower()
    return BRAND_ALIASES.get(t, t.title())

def norm_resolution(s: str) -> str:
    """Normalize to ####x####; accept aliases like QHD, handle × symbol and spaces."""
    if not s:
        return s
    t = s.strip().lower().replace("×", "x").replace(" ", "")
    if t in RES_ALIAS:
        return RES_ALIAS[t]
    m = re.search(r"(\d{3,4})x(\d{3,4})", t)
    return f"{m.group(1)}x{m.group(2)}" if m else s

def norm_storage(s: str) -> str:
    """Standardize storage string: uppercase units, remove spaces, convert TB->GB (decimal 1000)."""
    if not s:
        return s
    t = s.upper().replace(" ", "")
    # Convert N.TB to 1000*N GB
    t = re.sub(r"(\d+(?:\.\d+)?)TB", lambda m: f"{int(float(m.group(1))*1000)}GB", t)
    # Normalize NVMe casing
    t = t.replace("NVME", " NVMe")
    return t

def kg(v):
    return round(float(v), 3) if v is not None else v

def wh(v):
    return round(float(v), 1) if v is not None else v

def hz(v):
    return int(float(v)) if v is not None else v

if __name__ == "__main__":
    print("Brand:", norm_brand("hp inc."))          # Expect "HP"
    print("Resolution:", norm_resolution("FHD"))   # Expect "1920x1080"
    print("Resolution:", norm_resolution("1920 × 1080"))  # Expect "1920x1080"
    print("Storage:", norm_storage("1.5TB"))       # Expect "1500GB"
    print("Storage:", norm_storage("500 GB NVME")) # Expect "500GB NVMe"
    print("Weight:", kg("2.34567"))                # Expect 2.346
    print("Battery:", wh("55.678"))                # Expect 55.7
    print("Refresh:", hz("59.9"))                  # Expect 59