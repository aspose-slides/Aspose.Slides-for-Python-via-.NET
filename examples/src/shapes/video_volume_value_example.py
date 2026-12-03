import aspose.slides as slides


def video_volume_value_example(global_opts):
    # Set or change the video volume as a percentage.
    with open(global_opts.data_dir + "Wildlife.mp4", "rb") as video_file:
        video_data = video_file.read()

    with slides.Presentation() as pres:
        slide = pres.slides[0]
        video = pres.videos.add_video(video_data)
        video_frame = slide.shapes.add_video_frame(0, 0, 200, 200, video)

        # Set volume value
        video_frame.volume_value = 75.5

        pres.save(global_opts.out_dir + "VideoVolumeValueExample-out.pptx", slides.export.SaveFormat.PPTX)
