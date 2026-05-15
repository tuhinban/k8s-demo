# Helm Chart Packaging Training

This module demonstrates how to create and package a Helm chart.

## Chart Structure
A Helm chart is organized as a directory:
- `Chart.yaml`: Metadata about the chart (name, version, description).
- `values.yaml`: Default configuration values for the templates.
- `templates/`: Folder containing Kubernetes manifest templates.
- `_helpers.tpl`: Reusable template snippets.

## Packaging Steps

### 1. Lint the Chart
Before packaging, ensure the chart is well-formed:
```bash
helm lint my-app/
```

### 2. Dry Run / Template Rendering
Test what the Kubernetes YAML looks like with default values:
```bash
helm template my-app/
```

### 3. Package the Chart
Packaging compresses the chart directory into a `.tgz` file for distribution:
```bash
helm package my-app/
```
*Output: `Successfully packaged chart and saved it to: /path/to/my-app-0.1.0.tgz`*

### 4. Inspect the Package
```bash
helm show chart my-app-0.1.0.tgz
```

## Distributing the Chart
Once packaged, you can:
- Upload it to a **Chart Repository** (like ChartMuseum, Harbor, or GitHub Pages).
- Share the `.tgz` file directly.
- Use it in **OCI-compliant registries** (like Docker Hub or ACR).
