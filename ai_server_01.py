from flask import Flask, request, jsonify
import os
from models.report import load_patient_context
from models.volume import load_volume
from models.preprocess import preprocess
from models.registry import load_models
from models import localisation
from models.report_formatter import create_human_report
from models.report import save_report
from models import injury_context
from models.report_formatter import create_human_report
from models.report import save_report, load_patient_context
from models import consistency

app = Flask(__name__)



# --------------------------------------------------
# Load AI plugins
# --------------------------------------------------

AI_MODELS = load_models()

MODELS = list(AI_MODELS.keys())


print()
print("AI Server")
print("=" * 40)

print("Models:")

for model in MODELS:
    print(" -", model)

print()
print("Listening on http://127.0.0.1:5000")
print()


# --------------------------------------------------
# Status endpoint
# --------------------------------------------------

@app.route("/status", methods=["GET"])
def status():

    return jsonify({

        "status": "online",
        "version": "1.0",
        "models": MODELS

    })



# --------------------------------------------------
# Analyse endpoint
# --------------------------------------------------

@app.route("/analyse", methods=["POST"])
def analyse():

    data = request.json or {}

    study = data.get("study", "unknown")
    modality = data.get("modality", "")
    body = data.get("body", "")
    description = data.get("description", "")
    path = data.get("path", "")

    print()
    print("AI Analysis Request")
    print("=" * 40)
    print("Study      :", study)
    print("Modality   :", modality)
    print("Body       :", body)
    print("Description:", description)
    print("Path       :", path)
    print()

    # Validate input

    if not path:

        return jsonify({
            "status": "error",
            "message": "Missing DICOM path"
        }), 400


    if not os.path.exists(path):

        return jsonify({
            "status": "error",
            "message": "DICOM folder not found",
            "path": path
        }), 400

    # Load volume

    print("Loading CT volume...")

    try:
        volume = load_volume(path)

    except Exception as e:

        return jsonify({
            "status": "error",
            "message": "Unable to load volume",
            "error": str(e)
        }), 500

    print("Raw volume:", volume.shape)

    # Preprocess

    print("Preprocessing CT...")

    volume = preprocess(volume)

    print("Processed volume:", volume.shape)

    metadata = {

        "modality": modality,
        "body": body,
        "description": description

    }

    results = {}
    
    

    # --------------------------------------------------
    # Full volume fracture model
    # --------------------------------------------------

    if "fracture" in AI_MODELS:

        print("Running fracture model...")

        results["fracture"] = AI_MODELS["fracture"].analyse({

            "study": study,
            "volume": volume,
            "metadata": metadata

        })



    # --------------------------------------------------
    # Anatomical localisation
    # --------------------------------------------------

    print("Creating anatomical regions...")

    regions = localisation.crop_shoulder(volume)

    rib_volume = localisation.crop_ribs(regions["shoulder"])
    scapula_volume = localisation.crop_scapula(regions["shoulder"])

    # Temporary: use shoulder region for humerus until crop_humerus exists

    humerus_volume = localisation.crop_humerus(
    regions["shoulder"]
    )

    print("Rib volume:", rib_volume.shape)
    print("Scapula volume:", scapula_volume.shape)
    print("Humerus volume:", humerus_volume.shape)



    # --------------------------------------------------
    # Humerus model
    # --------------------------------------------------

    if "humerus" in AI_MODELS:

        print("Running humerus model...")

        results["humerus"] = AI_MODELS["humerus"].analyse({

            "volume": humerus_volume,
            "metadata": metadata

        })



    # --------------------------------------------------
    # Rib model
    # --------------------------------------------------

    if "ribs" in AI_MODELS:

        print("Running ribs model...")

        results["ribs"] = AI_MODELS["ribs"].analyse({

            "volume": rib_volume,
            "metadata": metadata

        })



    # --------------------------------------------------
    # Scapula model
    # --------------------------------------------------

    if "scapula" in AI_MODELS:

        print("Running scapula model...")

        results["scapula"] = AI_MODELS["scapula"].analyse({

            "volume": scapula_volume,
            "metadata": metadata

        })

    print()

    # --------------------------------------------------
    # Consistency checker
    # --------------------------------------------------

    print("Running consistency checker...")

    results["consistency"] = consistency.analyse({
    "metadata": metadata,
    "results": results
    })
    
    
    
    print()
    print("Analysis complete")
    study_info = {
        "date": data.get("study_date"),
        }
    response = {
        "status": "completed",
        "version": "1.0",
        "study": study,
        "study_date": study_info.get("date"),
        "modality": study_info.get("modality"),
        "body": body,
        "description": description,
        "images": study_info.get("images"),
        "volume_shape": list(volume.shape),
        "models": results
        }
        
    # Add previous injury/history
    context = injury_context.analyse(description)

    response["clinical_context"] = context

    # Generate human readable report
    report = create_human_report(response)

    response["report"] = report

    # Save JSON report
    save_report(response)

    # Save human readable text report
    with open(f"data/reports/study_{study}.txt", "w") as f:
        f.write(report)
    response["saved_report"] = f"data/reports/study_{study}.json"
    response["saved_text"] = f"data/reports/study_{study}.txt"

    return jsonify(response)



@app.route("/report", methods=["POST"])
def report():

    data = request.json or {}

    analysis = data.get("analysis")

    if not analysis:
        return jsonify({
            "status": "error",
            "message": "Missing analysis data"
        }), 400

    text = create_human_report(analysis)

    return jsonify({
        "status": "completed",
        "report": text
    })
    
   
    
# --------------------------------------------------
# Saved report endpoint
# --------------------------------------------------

@app.route("/report/<study_id>", methods=["GET"])
def saved_report(study_id):

    import json
    import os

    filename = f"data/reports/study_{study_id}.json"

    if not os.path.exists(filename):
        return jsonify({
            "status": "error",
            "message": "Report not found",
            "study": study_id
        }), 404

    with open(filename, "r") as f:
        report = json.load(f)

    return jsonify(report)
    
    
    
# --------------------------------------------------
# Batch analysis endpoint
# --------------------------------------------------

@app.route("/analyse_batch", methods=["POST"])
def analyse_batch():

    data = request.json or {}

    catalogs = data.get("catalogs", [1,2,3,4])

    root = data.get(
        "root",
        "/home/rob/Documents/NHS_Records_DPA_26_3578/ARCHUNZIPED"
    )

    body = data.get("body", "SHOULDER")

    results = {}

    for catalog in catalogs:

        path = os.path.join(
            root,
            str(catalog),
            "Images"
        )

        print()
        print("=" * 40)
        print("BATCH ANALYSIS:", catalog)
        print(path)
        print("=" * 40)


        if not os.path.exists(path):

            results[str(catalog)] = {
                "status": "error",
                "message": "Images folder missing",
                "path": path
            }

            continue


        index = json.load(open("data/dicom_index.json"))

        study_info = next(
            x for x in index
            if x["id"] == catalog
        )

        description = study_info["description"]
        study_date = study_info["date"]
        images = study_info["images"]

        with app.test_client() as client:

            response = client.post(
                "/analyse",
                json={
                    "study": catalog,
                    "modality": study_info["modality"],
                    "body": study_info["body"],
                    "description": description,
                    "study_date": study_date,
                    "images": images,
                    "path": path
                }
            )
            

            results[str(catalog)] = response.get_json()


    return jsonify({
        "status": "completed",
        "catalogs": results
    })

 
 
@app.route("/report/<study_id>/text", methods=["GET"])
def saved_report_text(study_id):

    import os

    filename = f"data/reports/study_{study_id}.txt"

    if not os.path.exists(filename):
        return jsonify({
            "status": "error",
            "message": "Text report not found",
            "study": study_id
        }), 404

    with open(filename, "r") as f:
        text = f.read()

    return text, 200, {"Content-Type": "text/plain; charset=utf-8"}   
 
 
 
    
# --------------------------------------------------
# Main
# --------------------------------------------------

if __name__ == "__main__":

    app.run(

        host="127.0.0.1",
        port=5000

    )
