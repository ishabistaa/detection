from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from ultralytics import YOLO
import tempfile
import os
import traceback
import random

# ======================
# RECOMMENDATION FUNCTION
# ======================
def generate_recommendation(skin_type, problems):
    base_intro = [
        "After carefully analyzing your skin,",
        "Based on your current skin condition,",
        "Upon evaluating your skin image, it appears that",
        "From the analysis of your facial skin,"
    ]

    skin_type_tips = {
        "oily": (
            "your skin tends to produce excess oil, which can clog pores easily. "
            "Using lightweight, oil-free, and non-comedogenic products can help maintain balance. "
            "Gentle foaming cleansers are recommended to remove excess oil without over-drying."
        ),
        "dry": (
            "your skin appears dehydrated and slightly sensitive. "
            "Focus on hydration by using gentle, creamy cleansers and rich moisturizers. "
            "Avoid frequent washing and harsh products that can further damage the skin barrier."
        ),
        "normal": (
            "your skin appears well-balanced. "
            "Maintaining a consistent routine with mild cleansing, moisturization, and sun protection "
            "will help preserve your skin's natural health."
        )
    }

    # FIXED: Match exact model output - all lowercase versions
    # Model classes: Darkcircle, Acne_marks, Blackheads, Solar_lentigo, Perioral_hyperpigmentation, Acne_vulgaris, Acne, Melasma
    problem_tips = {
        "darkcircle": [
            "Adequate rest and hydration are essential for improvement.",
            "Gentle eye creams and avoiding rubbing help reduce discoloration.",
            "Managing stress and a healthy lifestyle positively affect under-eye appearance."
        ],
        "acne_marks": [
            "Post-inflammatory hyperpigmentation occurs after acne heals; sun protection helps marks fade.",
            "Gentle exfoliation and skin-soothing products improve skin texture.",
            "Avoid picking at acne to prevent long-lasting marks."
        ],
        "blackheads": [
            "Regular gentle cleansing and mild exfoliation can reduce blackhead formation.",
            "Avoid aggressive scrubbing, which may irritate the skin.",
            "Using lightweight, non-comedogenic products helps keep pores clear."
        ],
        "solar_lentigo": [
            "Protecting the skin from UV exposure is the most important preventive measure.",
            "Antioxidant-based skincare may help improve overall skin tone.",
            "Regular sunscreen use prevents spots from becoming darker."
        ],
        "perioral_hyperpigmentation": [
            "Avoid harsh products and excessive rubbing; consistent sunscreen prevents darkening.",
            "Gentle brightening ingredients and proper care improve the area gradually.",
            "Sun protection and patience are key for visible results."
        ],
        "acne_vulgaris": [
            "Cleansing twice daily and avoiding touching or picking the skin can help reduce breakouts.",
            "Using non-comedogenic products and avoiding heavy cosmetics supports healing.",
            "Lifestyle factors such as stress, diet, and sleep can influence acne."
        ],
        "acne": [
            "Maintain a consistent cleansing routine to reduce oil and prevent clogged pores.",
            "Avoid touching or picking at acne-prone areas to prevent scarring.",
            "Consider using gentle, non-comedogenic products designed for acne-prone skin."
        ],
        "melasma": [
            "Daily use of broad-spectrum sunscreen is essential to prevent darkening of existing patches.",
            "Brightening ingredients like vitamin C or niacinamide may gradually improve uneven tone.",
            "Long-term management of melasma requires sun protection and patience."
        ]
    }

    intro = random.choice(base_intro)
    skin_text = skin_type_tips.get(skin_type.lower() if skin_type else "normal", "")

    problem_recommendations = []
    for problem in problems:
        # Normalize: lowercase and keep underscores
        normalized_problem = problem.lower().strip()
        
        tips = problem_tips.get(normalized_problem)
        if tips:
            problem_recommendations.append(f"- {random.choice(tips)}")
            print(f"✅ Found tips for: {problem} -> {normalized_problem}")
        else:
            print(f"⚠️ No tips found for: {problem} -> {normalized_problem}")

    if not problem_recommendations:
        return f"{intro} {skin_text}\n\nNo significant skin conditions were detected. Maintain a healthy skincare routine."

    recommendation = (
        f"{intro} {skin_text}\n\n"
        "Based on the detected skin conditions:\n"
        + "\n".join(problem_recommendations)
    )

    return recommendation

# ======================
# FASTAPI SETUP
# ======================
app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load models globally
try:
    classification_model = YOLO("models/classify_best.pt")
    print("✅ Classification model loaded")
except Exception as e:
    print(f"❌ Error loading classification model: {e}")
    classification_model = None

try:
    detection_model = YOLO("models/detects_best.pt")
    print("✅ Detection model loaded")
    if detection_model:
        print(f"📋 Detection model classes: {detection_model.names}")
except Exception as e:
    print(f"❌ Error loading detection model: {e}")
    detection_model = None

# Always use mapping-based recommendation
recommendation_function = generate_recommendation

# ======================
# ROUTES
# ======================
@app.get("/")
async def root():
    return {
        "status": "API is running",
        "version": "1.0",
        "recommendation_module": "mapping-based"
    }

@app.get("/test-recommendation")
async def test_recommendation():
    # Test with actual model class names
    rec = generate_recommendation("dry", ["Darkcircle", "Acne_vulgaris", "Melasma"])
    return {"recommendation": rec}

@app.post("/analyze")
async def analyze_image(file: UploadFile = File(...)):
    if not classification_model or not detection_model:
        raise HTTPException(status_code=500, detail="Models not loaded")

    contents = await file.read()

    with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as tmp:
        tmp.write(contents)
        tmp_path = tmp.name

    try:
        # STEP 1: Classification
        class_results = classification_model(tmp_path)
        probs = class_results[0].probs
        top_class = probs.top1
        confidence = float(probs.top1conf)
        skin_type = classification_model.names[top_class]

        # STEP 2: Detection
        detect_results = detection_model(tmp_path, conf=0.1)
        result = detect_results[0]
        boxes = result.boxes

        detections = []
        breakdown = {name: 0 for _, name in detection_model.names.items()}
        detected_problem_list = []

        for box in boxes:
            cls = int(box.cls[0])
            conf = float(box.conf[0])
            xyxy = box.xyxy[0].cpu().numpy()
            class_name = detection_model.names[cls]

            breakdown[class_name] += 1
            detected_problem_list.append(class_name)

            detections.append({
                "type": class_name,
                "confidence": round(conf * 100, 2),
                "bbox": {
                    "xmin": float(xyxy[0]),
                    "ymin": float(xyxy[1]),
                    "xmax": float(xyxy[2]),
                    "ymax": float(xyxy[3])
                }
            })

        # Debug logging
        print(f"🔍 Detected problems: {detected_problem_list}")
        print(f"🔍 Skin type: {skin_type}")

        # STEP 3: Recommendation
        recommendation_text = recommendation_function(
            skin_type=skin_type,
            problems=detected_problem_list
        )

        # Debug logging
        print(f"📝 Generated recommendation ({len(recommendation_text)} chars):")
        print(recommendation_text)
        print("=" * 50)

        # STEP 4: Build response
        response_data = {
            "success": True,
            "skin_type": skin_type,
            "classification_confidence": round(confidence * 100, 2),
            "total_detections": len(detections),
            "breakdown": breakdown,
            "detections": detections,
            "recommendation": recommendation_text
        }

        return JSONResponse(content=response_data)

    except Exception as e:
        print(f"❌ Error during analysis: {str(e)}")
        print(traceback.format_exc())
        raise HTTPException(status_code=500, detail=str(e))

    finally:
        try:
            os.unlink(tmp_path)
        except:
            pass