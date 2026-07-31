from models.volume import load_series
import pydicom

# Folder containing all DICOM files
folder = "/home/rob/Documents/NHS_Records_DPA_26_3578/ARCHUNZIPED/5/Images"

# Clavicle - Bone SeriesInstanceUID
series_uid = "1.2.840.113619.2.416.283253592278327218210915085863530477591"

print()
print("Loading DICOM series...")
print()

series = load_series(folder, series_uid)

print("Number of slices :", len(series))
print()

if len(series) == 0:
    print("No slices found.")
    raise SystemExit

# Read first slice
first = pydicom.dcmread(series[0])

print("Series Description :", first.SeriesDescription)
print("Patient            :", getattr(first, "PatientName", "Unknown"))
print("Study              :", getattr(first, "StudyDescription", "Unknown"))
print("Rows               :", first.Rows)
print("Columns            :", first.Columns)
print("First Instance     :", getattr(first, "InstanceNumber", "Unknown"))

print()

# Read last slice
last = pydicom.dcmread(series[-1])

print("Last Instance      :", getattr(last, "InstanceNumber", "Unknown"))

print()
print("First five files")
print("-" * 40)

for f in series[:5]:
    print(f)

print()
print("Last five files")
print("-" * 40)

for f in series[-5:]:
    print(f)

print()
print("Volume test completed successfully.")
