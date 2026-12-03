import os
import aspose.slides as slides


def compress_presentation_example(global_opts):
    # Reduce the presentation size by applying all available compression steps:
    # removing unused master and layout slides, compressing embedded fonts (keeping only used glyphs),
    # reducing picture resolution to 150 DPI and removing cropped areas of pictures.
    source_path = global_opts.data_dir + "demo.pptx"
    out_path = global_opts.out_dir + "DemoConverted.pptx"

    print("Presentation size before compression = {0:.3f} MB".format(os.path.getsize(source_path) / (1024.0 * 1024.0)))

    with slides.Presentation(source_path) as pres:
        slides.lowcode.Compress.compress_presentation(pres)
        pres.save(out_path, slides.export.SaveFormat.PPTX)

    print("Presentation size after compression = {0:.3f} MB".format(os.path.getsize(out_path) / (1024.0 * 1024.0)))
