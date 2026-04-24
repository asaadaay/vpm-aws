# Vulnerability & Patch Management on AWS

A layered vulnerability and patch management solution covering EC2 instances, Docker images, and application dependencies.

## Stack
- **IaC**: AWS CDK (Python)
- **Pipeline**: AWS CodePipeline
- **Scanning**: Grype + Syft
- **EC2 Patching**: AWS SSM Patch Manager

## Layers

### L1 - EC2 Patching
SSM patch baselines, patch groups, and maintenance windows for automated weekly OS patching.

### L2 - Dependency Scanning
Grype + Syft scan package manifests (requirements.txt, package.json etc.) early in the pipeline before the image is built.

### L3 - Docker Image Scanning
Syft generates an SBOM from built images, Grype scans for CVEs before pushing to ECR. Pipeline fails on CRITICAL findings. Scheduled weekly re-scans for images already in ECR.

## AMI Backup
After each maintenance window, a Lambda automatically snapshots patched EC2s as AMIs tagged with patch date, baseline, and compliance status. Retention policy cleans up old snapshots.
