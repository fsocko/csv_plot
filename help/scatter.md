# Scatter Graph

Plot X/Y observations as independent points.

Useful for finding correlations, clusters, outliers, and relationships between values.

## Example

```bash
csvplot data.csv scatter \
 --x temperature \
 --y pressure
```

## Options

--x

 X axis column

--y

 Comma-separated Y columns

--log-x

 Logarithmic X axis

--log-y

 Logarithmic Y axis

--title

 Custom graph title

--output

 Save PNG instead of plotext output