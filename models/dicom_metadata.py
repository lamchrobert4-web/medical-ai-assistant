import os
import json
import pydicom


def read_study_metadata(path):

    result = {
        "path": path,
        "files": 0,
        "patient": {},
        "study": {},
        "series": {},
        "scanner": {},
        "people": {}
    }


    for root, dirs, files in os.walk(path):

        for file in files:

            if not file.lower().endswith(".dcm"):
                continue

            filename = os.path.join(
                root,
                file
            )

            try:
                ds = pydicom.dcmread(
                    filename,
                    stop_before_pixels=True
                )

            except Exception:
                continue


            result["files"] += 1


            # Patient

            result["patient"] = {

                "name":
                    str(ds.get("PatientName", "")),

                "id":
                    str(ds.get("PatientID", "")),

                "birth_date":
                    str(ds.get("PatientBirthDate", "")),

                "sex":
                    str(ds.get("PatientSex", ""))

            }


            # Study

            result["study"] = {

                "date":
                    str(ds.get("StudyDate", "")),

                "time":
                    str(ds.get("StudyTime", "")),

                "description":
                    str(ds.get("StudyDescription", "")),

                "accession":
                    str(ds.get("AccessionNumber", ""))

            }


            # Series

            result["series"] = {

                "description":
                    str(ds.get("SeriesDescription", "")),

                "number":
                    str(ds.get("SeriesNumber", ""))

            }


            # Scanner

            result["scanner"] = {

                "manufacturer":
                    str(ds.get("Manufacturer", "")),

                "model":
                    str(ds.get("ManufacturerModelName", "")),

                "software":
                    str(ds.get("SoftwareVersions", ""))

            }


            # People

            result["people"] = {

                "referring":
                    str(ds.get("ReferringPhysicianName", "")),

                "operator":
                    str(ds.get("OperatorsName", "")),

                "performing":
                    str(ds.get("PerformingPhysicianName", ""))

            }


            # one DICOM header is enough

            break


        if result["files"]:

            break


    return result



def save_metadata(path, output):

    data = read_study_metadata(path)

    with open(
        output,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            data,
            f,
            indent=4,
            ensure_ascii=False
        )


    return data
