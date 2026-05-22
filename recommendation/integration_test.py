# Import detection & classification
from detect import detect_skin_problem
from classify import classify_skin_type

# Import recommendation system
from nlp.nlp_recommendation import get_recommendation_from_ai


def run_full_pipeline(image_path):
    """
    Full pipeline:
    Image → Detection → Classification → Recommendation
    """

    # Step 1: Detect skin problems (MULTIPLE)
    detected_problems = detect_skin_problem(image_path)
    print("Detected Skin Problems:", detected_problems)

    # Step 2: Classify skin type
    skin_type = classify_skin_type(image_path)
    print("Detected Skin Type:", skin_type)

    # Step 3: Generate recommendation
    recommendation = get_recommendation_from_ai(
        skin_type,
        detected_problems
    )

    print("\nGenerated Recommendation:\n")
    print(recommendation)


# Run test
if __name__ == "__main__":
    image = "test.jpg"
    run_full_pipeline(image)
