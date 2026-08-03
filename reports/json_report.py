def build_json_report(
    study,
    metadata,
    volume,
    results,
    context
):

    return {
        "status": "completed",
        "version": "1.0",

        "study": study,
        "study_date": metadata.get("study_date"),
        "modality": metadata.get("modality"),
        "body": metadata.get("body"),
        "description": metadata.get("description"),

        "images": volume.shape[0],
        "volume_shape": list(volume.shape),

        "models": results,
        "clinical_context": context
    }
