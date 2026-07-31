from models.report import save_report
from models import injury_context
from flask import Flask, request, jsonify
import os

from models.volume import load_volume
from models.preprocess import preprocess
from models.registry import load_models
from models import localisation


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
    context = injury_context.analyse(description)
    report = save_report(response)

    response["context"] = context
    response["report"] = report

    return jsonify(response)
    print()
    print("Injury context")
    print("----------------")
    print(context)
    
    
    
    print()
    report = save_report(
    response
    )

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
        
        "report": report,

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
    
    
    report = save_report(response)

    response["context"] = context
    response["report"] = report

return jsonify(response)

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
    print("Analysis complete")

    response["context"] = context

    response = {

    "status": "completed",
    "version": "1.0",
    "study": study,
    "body": body,
    "description": description,
    "volume_shape": list(volume.shape),
    "models": results

    }

    report = save_report(response)

    response["report"] = report

    
print()
print("Analysis complete")

response = {

    "status": "completed",
    "version": "1.0",
    "study": study,
    "body": body,
    "description": description,
    "volume_shape": list(volume.shape),
    "models": results

}

response["context"] = context

report = save_report(response)

response["report"] = report

return jsonify(response)

return jsonify(response)

response = {

    "status": "completed",
    "version": "1.0",
    "study": study,
    "body": body,
    "description": description,
    "volume_shape": list(volume.shape),
    "models": results

    }

    report = save_report(response)

    response["report"] = report



# --------------------------------------------------
# Main
# --------------------------------------------------

if __name__ == "__main__":

    app.run(

        host="127.0.0.1",
        port=5000

    )
