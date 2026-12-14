# Video-to-Point-Cloud Pipeline

Computer science capstone at Ariel University. The goal was to turn recorded footage into a combined 3D point cloud. The Python scripts handle frame selection and orchestrate the reconstruction and merge tools rather than reimplementing photogrammetry.

![Combined point-cloud output from the capstone](PointClouds%20Screenshots/v1_v2_v3_v4_ply.png)

## Pipeline

| Stage | Implementation | Output |
| --- | --- | --- |
| Select frames | [video2Images.py](video2Images.py) uses OpenCV and compares frame quality and motion. | Candidate image frames |
| Reconstruct | [images2PointCloud.py](images2PointCloud.py) calls Meshroom. | Reconstruction output |
| Align and combine | [combinePointClouds.py](combinePointClouds.py) calls CloudCompare with an ICP alignment step. | Combined model |

## Try it

Install the Python packages in [requirements.txt](requirements.txt). Meshroom and CloudCompare are separate dependencies; check the paths used by the wrappers before trying their full pipeline. The Meshroom wrapper currently expects a machine-specific executable path. Set it for your machine before running that stage; CloudCompare must be discoverable on your path. The commands below show the supported syntax without running the external programs.

```bash
python video2Images.py --help
python images2PointCloud.py --help
python combinePointClouds.py --help
```

Results depend on capture quality, overlap, scene geometry, and the external tool versions. This is a capstone pipeline and not a reproducibility or accuracy benchmark.

[Capstone report](Final_Project.pdf) · [Output examples](PointClouds%20Screenshots/) · [Sample point clouds](PointClouds/)
