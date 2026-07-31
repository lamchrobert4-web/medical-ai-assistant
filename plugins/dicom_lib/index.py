from pydicom import dcmread


def show_info(filename):

    ds = dcmread(
        filename,
        stop_before_pixels=True,
        force=True
    )

    print()
    print("DICOM Information")
    print("-" * 40)

    print("Patient:",
          getattr(ds, "PatientName", "unknown"))

    print("Date:",
          getattr(ds, "StudyDate", "unknown"))

    print("Modality:",
          getattr(ds, "Modality", "unknown"))

    print("Body:",
          getattr(ds, "BodyPartExamined", "unknown"))
