# Bar Graph

Plot one or more bar series.

Supports both traditional bar charts and grouped bar charts.

## Examples

Simple bar chart:

```bash
csvplot sales.csv bar \
 --x month \
 --y revenue
```

Grouped bar chart:

```bash
csvplot sales.csv bar \
 --x month \
 --y revenue \
 --group department
```

## Options

--x

 X axis column

--y

 Y column(s)

--group

 Group bars by a category column

 When specified, exactly one Y column must be supplied.

 Example:

 ```bash
 csvplot sales.csv bar \
  --x month \
  --y revenue \
  --group department
 ```

--log-y

 Logarithmic Y axis

--title

 Custom graph title

--output

 Save PNG instead of plotext output

## Notes

When using `--group`, the X axis defines the primary categories and the group column defines the individual coloured bar series shown for each X-axis value.