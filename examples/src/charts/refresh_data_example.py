import aspose.slides as slides


def charts_refresh_data_example(global_opts):
    # Refresh chart data by reloading it from the source workbook.
    with slides.Presentation(global_opts.data_dir + "ChartPresentation.pptx") as pres:
        chart = pres.slides[0].shapes[0]

        # Refresh the data of a single chart
        chart.chart_data.refresh_data()

        # Refresh the data of all charts in the presentation
        pres.refresh_charts_data()
