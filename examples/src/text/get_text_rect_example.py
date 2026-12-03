import aspose.slides as slides


def get_text_rect_example(global_opts):
    # Get the text rectangle defined by the parent shape's geometry.
    with slides.Presentation(global_opts.data_dir + "CustomShapes.pptx") as pres:
        shape = pres.slides[0].shapes[0]
        text_rect = shape.text_frame.get_text_rect()

        print("Shape rect: X={0}, Y={1}, Width={2}, Height={3}".format(shape.x, shape.y, shape.width, shape.height))
        print("Text rect: X={0}, Y={1}, Width={2}, Height={3}".format(
            text_rect.x, text_rect.y, text_rect.width, text_rect.height))
