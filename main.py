import os
import glob

import xarray as xr
import rioxarray as rxr

# Input / Output
input_folder = r"path/to/input_tiffs"
output_nc = "timeseries.nc"

files = sorted(glob.glob(os.path.join(input_folder, "band_*.tif")))

if not files:
    raise FileNotFoundError("No TIFF files found.")

print(f"Found {len(files)} TIFF files")

rasters = []

for i, file in enumerate(files, start=1):

    print(f"Reading {os.path.basename(file)}")

    da = rxr.open_rasterio(file).squeeze()

    da = da.expand_dims(time=[i])

    rasters.append(da)

ts = xr.concat(rasters, dim="time")

ts.name = "Value"

ds = ts.to_dataset()

ds.to_netcdf(output_nc)

print("\nFinished.")
print(f"Output: {output_nc}")
