# Histogram

Display the distribution of values in a column.

Histograms are useful for:

- Finding outliers
- Understanding value distributions
- Analysing benchmark and latency data
- Checking whether data is clustered or spread out

## Example

```bash
csvplot latency.csv histogram \
 --x latency
```

## Options

--x

 Column to analyse

--bins

 Number of histogram buckets

 Default: 20

--title

 Custom graph title

--output

 Save PNG
 
## Example Data

```csv
latency
48
50
51
49
50
52
48
49
120
```

The histogram will show that most values cluster around 50 while 120 is an outlier.
