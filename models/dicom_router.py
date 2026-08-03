# models/dicom_router.py

def route(study):

    modality = study.get("modality","").upper()
    body = study.get("body","").upper()
    description = study.get("description","").upper()


    if modality == "CT" and (
        "SHOULDER" in body or
        "CLAVICLE" in description
    ):
        return {
            "pipeline": "trauma_ct",
            "reason": "Shoulder/clavicle CT"
        }


    if modality == "US" and "LIVER" in description:
        return {
            "pipeline": "liver_us",
            "reason": "Liver ultrasound"
        }


    if modality == "CT" and "HEAD" in body:
        return {
            "pipeline": "brain_ct",
            "reason": "Head CT"
        }


    return {
        "pipeline": "unknown",
        "reason": "No matching AI pipeline"
    }
