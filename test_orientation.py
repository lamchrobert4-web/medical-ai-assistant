import pydicom

path = "/home/rob/Documents/NHS_Records_DPA_26_3578/ARCHUNZIPED/5/Images/1.2.840.113619.2.416.1509320366547997547487127200332128726.222.dcm"

ds = pydicom.dcmread(path, stop_before_pixels=True)

print("Orientation")
print("----------------")

print("Patient Position:")
print(ds.PatientPosition)

print()

print("Image Orientation:")
print(ds.ImageOrientationPatient)

print()

print("Pixel Spacing:")
print(ds.PixelSpacing)

print()

print("Rows:", ds.Rows)
print("Cols:", ds.Columns)
