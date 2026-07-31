from models.volume import load_volume
from models.preprocess import preprocess
from models import localisation

volume = load_volume(
"/home/rob/Documents/NHS_Records_DPA_26_3578/ARCHUNZIPED/5/Images"
)

volume = preprocess(volume)

print(volume.shape)

print(
    localisation.crop_ribs(volume).shape
)

print(
    localisation.crop_scapula(volume).shape
)
