import aspose.slides as slides


def charts_label_shape_type_example(global_opts):
    # Set the shape of individual data labels in a chart series.
    with slides.Presentation(global_opts.data_dir + "LabelShapeType.pptx") as pres:
        line_series = pres.slides[0].shapes[1].chart_data.series[0]

        def set_label_shape(label_index, shape_type, color):
            label = line_series.labels[label_index]
            label.label_shape_type = shape_type
            label.data_label_format.format.fill.fill_type = slides.FillType.SOLID
            label.data_label_format.format.fill.solid_fill_color.color = color

        set_label_shape(0, slides.ShapeType.ELLIPSE, slides.Color.blue)
        set_label_shape(1, slides.ShapeType.CLOUD, slides.Color.green)
        set_label_shape(2, slides.ShapeType.EQUAL_MATH, slides.Color.yellow)
        set_label_shape(3, slides.ShapeType.CALLOUT_DOWN_ARROW, slides.Color.red)

        pres.save(global_opts.out_dir + "LabelShapeType-out.pptx", slides.export.SaveFormat.PPTX)
