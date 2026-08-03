
def build_text_report(response):
    return create_human_report(response)

    report = []

    report.append("AI TRAUMA ANALYSIS REPORT")
    report.append("=" * 40)

    report.append("")

    report.append(
        f"Study: {response.get('study')}"
    )

    study_date = response.get("study_date")

    if study_date:
        try:
            formatted_date = (
                f"{study_date[0:4]}-"
                f"{study_date[4:6]}-"
                f"{study_date[6:8]}"
            )
        except Exception:
            formatted_date = study_date

        report.append(
            f"Study Date: {formatted_date}"
        )

    report.append(
        f"Modality: {response.get('modality')}"
    )

    if response.get("images"):
        report.append(
            f"Images: {response.get('images')}"
    )

    report.append(
        f"Body: {response.get('body')}"
    )

    report.append(
        f"Description: {response.get('description')}"
    )

    report.append("")

    report.append(
        f"Description: {response.get('description')}"
    )

    report.append("")
    report.append("FINDINGS")
    report.append("-" * 40)

    models = response.get("models", {})

    for name, result in models.items():

        report.append("")
        report.append(name.upper())

        if "finding" in result:
            report.append(
                f"Finding: {result['finding']}"
            )

        if "confidence" in result:
            report.append(
                f"Confidence: {result['confidence']}"
            )

        if "suspicious_slice" in result:
            report.append(
                f"Suspicious slice: {result['suspicious_slice']}"
            )

        if "suspicious_slices" in result:
            slices = [
                x["slice"]
                for x in result["suspicious_slices"]
            ]
            report.append(
                f"Suspicious slices: {slices}"
            )


    report.append("")
    report.append("TECHNICAL")
    report.append("-" * 40)

    report.append(
        f"Volume shape: {response.get('volume_shape')}"
    )

    return "\n".join(report)
