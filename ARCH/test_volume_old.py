from models.volume import load_series
import pydicom

folder = "/home/rob/Documents/NHS_Records_DPA_26_3578/ARCHUNZIPED/5/Images"

uid = "1.2.840.113619.2.416.283253592278327218210915085863530477591"

series = load_series(folder, uid)

print("Slices:", len(series))

ds = pydicom.dcmread(series[0])

print("Series :", ds.SeriesDescription)
print("Rows   :", ds.Rows)
print("Cols   :", ds.Columns)
print("First  :", ds.InstanceNumber)

ds = pydicom.dcmread(series[-1])

print("Last   :", ds.InstanceNumber)
