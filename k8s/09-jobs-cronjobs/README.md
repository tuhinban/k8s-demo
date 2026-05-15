# Module 09: Jobs and CronJobs

This module covers how to run batch workloads and scheduled tasks in Kubernetes.

## Concepts

### 1. Job
A **Job** creates one or more Pods and ensures that a specified number of them successfully terminate. It is ideal for one-off tasks like:
- Database migrations.
- Batch data processing.
- Image resizing.

### 2. CronJob
A **CronJob** manages Jobs on a time-based schedule. It is essentially a "crontab" for Kubernetes. It is used for:
- Periodic backups.
- Generating nightly reports.
- Cleaning up temporary files.

## Files
- `job.yaml`: A simple Job that calculates Pi to 2000 places.
- `cronjob.yaml`: A CronJob that runs every minute to print the current date.

## How to use

1. **Run the Job**:
   ```bash
   kubectl apply -f job.yaml
   ```
   Check status:
   ```bash
   kubectl get jobs
   kubectl get pods --selector=job-name=pi
   ```

2. **Run the CronJob**:
   ```bash
   kubectl apply -f cronjob.yaml
   ```
   Check status:
   ```bash
   kubectl get cronjobs
   kubectl get jobs # Wait a minute for a job to be created
   ```
