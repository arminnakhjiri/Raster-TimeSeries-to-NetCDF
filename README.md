# Raster-TimeSeries-to-NetCDF

This repository provides a **Python workflow** for converting a sequence of GeoTIFF rasters into a **NetCDF time-series cube** using xarray.

The resulting dataset preserves spatial metadata while organizing raster observations along a temporal dimension, making it suitable for large-scale spatiotemporal analysis.

---

## 📌 Overview

- **Input:** Sequential GeoTIFF files
- **Method:** Stack rasters along a time dimension
- **Output:** NetCDF (.nc)

---

## 🧰 Python Dependencies

```bash
pip install xarray rioxarray rasterio pandas netcdf4
```

---

## 🧪 Workflow

1. Read all GeoTIFF files from the input directory.
2. Assign a temporal index to each raster.
3. Stack rasters into a three-dimensional xarray object.
4. Convert the data array into an xarray Dataset.
5. Export the dataset as a NetCDF file.

---

## 📁 Output

- **timeseries.nc** — NetCDF time-series cube

---

## Applications

Typical applications include:

- Spatiotemporal raster analysis
- Earth observation data cubes
- Environmental monitoring
- Climate datasets
- Machine learning preprocessing

---

## 📄 License

MIT License

---

## Author

**Armin Nakhjiri**  
Remote Sensing Scientist  
✉️ Nakhjiri.Armin@gmail.com

---

*Simple tools for efficient geospatial data processing.*
