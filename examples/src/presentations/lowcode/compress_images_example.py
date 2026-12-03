import os
import aspose.slides as slides


def compress_images_example(global_opts):
    # Reduce the resolution of all pictures and delete their cropped areas,
    # similar to PowerPoint's "Compress Pictures" applied to all pictures.
    source_path = global_opts.data_dir + "demo.pptx"
    out_path = global_opts.out_dir + "DemoConvertedImage.pptx"

    print("Presentation size before compression = {0:.3f} MB".format(os.path.getsize(source_path) / (1024.0 * 1024.0)))

    with slides.Presentation(source_path) as pres:
        slides.lowcode.Compress.compress_images(pres, slides.export.PicturesCompression.DPI150)
        pres.save(out_path, slides.export.SaveFormat.PPTX)

    print("Presentation size after compression = {0:.3f} MB".format(os.path.getsize(out_path) / (1024.0 * 1024.0)))
