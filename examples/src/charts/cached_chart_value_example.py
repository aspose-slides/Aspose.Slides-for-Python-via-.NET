import math

import aspose.slides as slides


def print_cached_value(cached_value):
    if cached_value.data is None:
        print("No cached data")

    value = cached_value.to_double()
    if not math.isnan(value):
        print("Numeric cached data:", value)

    print("String cached data:", str(cached_value))


def charts_cached_chart_value_example(global_opts):
    # Print all cached values of all chart series.
    with slides.Presentation(global_opts.data_dir + "Presentation_BubbleSizeRepresentation.pptx") as pres:
        chart = pres.slides[0].shapes[0]
        for series in chart.chart_data.series:
            for point in series.data_points:
                print_cached_value(point.cached_value)
                print_cached_value(point.cached_x_value)
                print_cached_value(point.cached_y_value)
                print_cached_value(point.cached_bubble_size)
