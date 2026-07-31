from models.volume import load_volume
from models.preprocess import preprocess
from models.registration import register
from models.visualize import save_difference


old = load_volume(
"/home/rob/Documents/NHS_Records_DPA_26_3578/ARCHUNZIPED/3/Images"
)

new = load_volume(
"/home/rob/Documents/NHS_Records_DPA_26_3578/ARCHUNZIPED/5/Images"
)


old = preprocess(old)
new = preprocess(new)


old = register(
    old,
    new
)


result = save_difference(
    old,
    new,
    "output/test_compare"
)


print(
    "Saved slices:",
    result
)
