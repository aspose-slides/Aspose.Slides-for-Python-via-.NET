import aspose.slides as slides


def prefer_registered_fonts_over_embedded(global_opts):
    # Prefer registered fonts (system or loaded) over embedded fonts
    # with the same font name and style.
    with slides.Presentation(global_opts.data_dir + "EmbeddedFonts.pptx") as pres:
        pres.fonts_manager.prefer_registered_fonts_over_embedded = True
        pres.save(global_opts.out_dir + "PreferRegisteredFontsOverEmbedded-out.pdf", slides.export.SaveFormat.PDF)
