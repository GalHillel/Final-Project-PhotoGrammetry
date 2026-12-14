# Video-to-Point-Cloud Pipeline

Computer science capstone at Ariel University. The goal was to turn recorded footage into a combined 3D point cloud. The Python scripts handle frame selection and orchestrate the reconstruction and merge tools rather than reimplementing photogrammetry.

![Combined point-cloud output from the capstone](PointClouds%20Screenshots/v1_v2_v3_v4_ply.png)

## Pipeline

| Stage | Implementation | Output |
| --- | --- | --- |
| Select frames | [video2Images.py](video2Images.py) uses OpenCV and compares frame quality and motion. | Candidate image frames |
| Reconstruct | [images2PointCloud.py](images2PointCloud.py) calls Meshroom. | Reconstruction output |
| Align and combine | [combinePointClouds.py](combinePointClouds.py) calls CloudCompare with an ICP alignment step. | Combined model |

## Run the pipeline locally

```bash
python -m pip install -r requirements.txt
python video2Images.py input.mp4 frames 60
python images2PointCloud.py frames reconstruction
python combinePointClouds.py first-mesh.obj second-mesh.obj combined model
```

- **Frame selection:** OpenCV scores sharpness with Laplacian variance and estimates motion with Farnebäck optical flow. Tune `--sharpness_threshold` and `--motion_threshold` to balance frame quality with view overlap.
- **Reconstruction:** install Meshroom separately. Put `meshroom_batch` on PATH, set `MESHROOM_BATCH`, or pass `--meshroom /path/to/meshroom_batch`.
- **Alignment and merging:** install CloudCompare separately and put it on PATH. The wrapper expects a `texturedMesh_MERGED*.bin` result; this is not a general-purpose point-cloud merge command. The paths above are illustrative, not bundled inputs.

For a review, compare which frames survive two different thresholds and explain how ICP depends on a good starting alignment and enough shared geometry. Use capture footage you own or have permission to share.

Results depend on capture quality, overlap, scene geometry, and the external tool versions. This is a capstone pipeline and not a reproducibility or accuracy benchmark.

[Capstone report](Final_Project.pdf) · [Output examples](PointClouds%20Screenshots/) · [Sample point clouds](PointClouds/)
