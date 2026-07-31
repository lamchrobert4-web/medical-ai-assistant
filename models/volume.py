import os
import numpy as np
import pydicom



def find_best_series(folder):

    series = {}


    for name in os.listdir(folder):

        if not name.lower().endswith(".dcm"):
            continue


        path = os.path.join(
            folder,
            name
        )


        try:

            ds = pydicom.dcmread(
                path,
                stop_before_pixels=True
            )


            uid = getattr(
                ds,
                "SeriesInstanceUID",
                None
            )


            if not uid:
                continue



            if uid not in series:

                series[uid] = {

                    "count": 0,

                    "description":
                        getattr(
                            ds,
                            "SeriesDescription",
                            ""
                        ),

                    "modality":
                        getattr(
                            ds,
                            "Modality",
                            ""
                        ),

                    "thickness":
                        float(
                            getattr(
                                ds,
                                "SliceThickness",
                                99
                            )
                        ),

                    "orientation":
                        getattr(
                            ds,
                            "ImageOrientationPatient",
                            []

                        )

                }


            series[uid]["count"] += 1



        except Exception:

            pass



    if not series:

        raise Exception(
            "No DICOM series found"
        )



    #
    # Score series
    #

    for uid, s in series.items():

        score = 0



        # CT preferred

        if s["modality"] == "CT":

            score += 30



        # More images

        score += min(
            s["count"] / 10,
            50
        )



        # Thin slices

        if s["thickness"] < 1:

            score += 20

        elif s["thickness"] < 2:

            score += 10



        desc = (
            s["description"]
            .lower()
        )



        # Penalise scout/localizer

        if (
            "scout" in desc
            or
            "topogram" in desc
            or
            "localizer" in desc
        ):

            score -= 100



        # Prefer axial

        if "ax" in desc:

            score += 20



        if "sag" in desc:

            score -= 10



        if "cor" in desc:

            score -= 10



        s["score"] = score



    best = max(
        series,
        key=lambda x: series[x]["score"]
    )



    print()

    print("Series selection")

    print("----------------")

    print(
        "UID:",
        best
    )

    print(
        "Images:",
        series[best]["count"]
    )

    print(
        "Description:",
        series[best]["description"]
    )

    print(
        "Thickness:",
        series[best]["thickness"]
    )

    print(
        "Score:",
        round(
            series[best]["score"],
            1
        )
    )


    return best




def load_series(folder, series_uid):

    files = []


    for name in os.listdir(folder):

        if not name.lower().endswith(".dcm"):

            continue


        path = os.path.join(
            folder,
            name
        )


        try:

            ds = pydicom.dcmread(
                path,
                stop_before_pixels=True
            )


            if getattr(
                ds,
                "SeriesInstanceUID",
                ""
            ) == series_uid:


                files.append(
                    (
                        getattr(
                            ds,
                            "InstanceNumber",
                            0
                        ),

                        path

                    )
                )


        except Exception:

            pass



    files.sort(
        key=lambda x: x[0]
    )


    return [
        path
        for _, path in files
    ]





def load_volume(folder):


    series_uid = find_best_series(
        folder
    )



    files = load_series(
        folder,
        series_uid
    )



    slices = []



    for path in files:


        ds = pydicom.dcmread(
            path
        )


        slices.append(
            ds.pixel_array.astype(
                np.float32
            )
        )



    volume = np.stack(
        slices
    )



    return volume
