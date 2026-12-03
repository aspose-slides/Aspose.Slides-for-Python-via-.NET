import aspose.slides as slides


def charts_cached_value_example(global_opts):
    # Print all cached chart category values.
    with slides.Presentation(global_opts.data_dir + "ChartPresentation.pptx") as pres:
        chart = pres.slides[0].shapes[0]
        for category in chart.chart_data.categories:
            cached_value = category.cached_value
            print("No cached data" if cached_value.data is None else str(cached_value))
