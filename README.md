# csvplot

CSV plotting and analysis utility.

Planned Features: line, scatter, xy, bar, hist, barline, corr, matrix, filtering, rolling averages, trendlines, Pearson correlation, log axes, date auto-detection.


# Current Status

## Working

- Plugin discovery via `plots/__init__.py`
- Dynamic loading of plot modules
- Plot-specific help files
- CSV Import / Plot image output

### Line:
- Multiple Y-series

### Bar:
Single and grouped series.

Grouped bars:

csvplot.py example_csv/grouped.csv bar     --x month     --y revenue
   --group department     --output output/grouped_styles.png


### Histogram

Histogram with bins.



## Examples:

```bash
$ py csvplot.py example_csv/sales.csv line --x date --y revenue,profit --output output/revenue_profit.png
```



### Command substitution to chafa:

```
$ chafa "$(csvplot.py example_csv/grouped.csv bar     --x month     --y revenue
   --group department     --output output/grouped_styles.png)"
```


# CSV Plot Roadmap

Prioritised feature list for future development.

## Current Feature Set

- [x] Line graph
- [x] Bar graph
- [x] Scatter graph
- [x] Automatic date detection
- [x] Automatic date formatting
- [x] PNG export
- [x] Rolling averages
- [x] Logarithmic axes
- [x] Automatic plot titles
- [x] Automatic axis labels
- [ ] Plotext terminal output


## High Priority


- [ ] Trend line support for scatter plots
  - Add `--trend`
  - Show regression line over scatter data
  - Makes correlation analysis significantly more useful

- [ ] Input row limiting
  - Add `--limit`
  - Useful for extremely large CSV files

  Something like: 

      pd.read_csv(
            filename,
          nrows=args.limit,
      )

- [ ] Statistics output
  - Add `--stats`
  - Show:
    - count
    - mean
    - median
    - standard deviation
    - minimum
    - maximum

- [X] Multi-series grouped bars
  - Display bars side-by-side rather than overlapping
  - Example:
    - Revenue
    - Profit
    - Cost
  - Same X-axis category

- [X] Sort by X axis
  - Add `--sort-x`
  - Sort data before plotting
  - Useful for dates and unordered datasets

- [ ] Row filtering
  - Add simple filtering support
  - Examples:
    - `--where "country=Portugal"`
    - `--where "revenue>1000"`
  - Avoid creating separate CSVs for simple queries



## Medium Priority

- [ ] Group by week
  - Add `--group-by week`
  - Aggregate date-based data automatically

- [ ] Group by month
  - Add `--group-by month`
  - Useful for business and financial reporting

- [ ] Group by weekday
  - Add `--group-by weekday`
  - Useful for activity pattern analysis


- [ ] Scatter plot correlation metric
  - Add `--correlation`
  - Display Pearson correlation coefficient alongside graph


## Lower Priority

- [ ] Box plot plugin
  - Show:
    - median
    - quartiles
    - outliers
  - Useful for comparing benchmark runs

- [ ] Heat map plugin
  - Useful for:
    - activity by weekday/hour
    - system monitoring
    - request volume analysis
    - occupancy analysis

- [ ] Area graph plugin
  - Useful for:
    - memory usage
    - disk usage
    - network traffic
    - stacked time series


- [X] Histogram plot
  - Display value distributions
  - Useful for benchmarking, performance analysis, latency measurements, and general CSV exploration


## Future Nice-to-Haves

- [ ] Moving average overlays
  - Plot both raw and smoothed data simultaneously

- [ ] Multiple Y axes
  - Example:
    - Revenue on left axis
    - Customer count on right axis

- [ ] Annotation support
  - Add labels to significant points
  - Maximum value
  - Minimum value
  - User-specified markers

- [ ] Automatic colour themes / Styles
  - Light theme
  - Dark theme
  - High contrast theme
  - Styles exist but could use polish








## Broken

### Plotext Backend

Current implementation was written against an older Plotext API.

Error:

```python
pltx.clear_figure()
```

does not exist in Plotext 6.1.0.

Investigation shows:

```python
pltx.figure
```

is now a figure object and the API appears significantly different.

Status:

```text
Not currently usable.
```

---

## Missing Features

### Plot Types

Planned:

```text
scatter
xy
barline
hist
corr
heatmap
```

### Analysis

Planned:

```text
trendline
correlation coefficients
rolling averages
summary statistics
filters
```

### Data Handling
Examples:

```bash
--filter "rpm > 2200"

--filter "altitude > 5000"
```

- Continue development using matplotlib.
- Treat Plotext backend as experimental until API is understood.



